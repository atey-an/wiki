import json
import plistlib
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_DIR))

from scripts import audit_privacy


class PrivacyAuditTests(unittest.TestCase):
    def make_project(self, files):
        temp = tempfile.TemporaryDirectory()
        root = Path(temp.name)
        for name, content in files.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(content, (dict, list)):
                path.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")
            else:
                path.write_text(content, encoding="utf-8")
        return temp, root

    def states(self, result):
        return {(item["data_type"], item["state"]) for item in result["findings"]}

    def test_detects_used_undisclosed_and_used_undeclared_location(self):
        temp, root = self.make_project(
            {
                "src/pages/index.vue": "export default { mounted(){ uni.getLocation({type:'gcj02'}) } }",
                "manifest.json": {"app-plus": {"distribute": {"android": {"permissions": []}}}},
                "privacy.md": "我们不会收集位置信息。",
            }
        )
        self.addCleanup(temp.cleanup)

        result = audit_privacy.audit_project(root)
        states = self.states(result)

        self.assertIn(("location", "used-undisclosed"), states)
        self.assertIn(("location", "used-undeclared"), states)
        self.assertTrue(result["evidence"]["source"])

    def test_aligned_camera_when_api_permission_and_policy_match(self):
        temp, root = self.make_project(
            {
                "src/camera.js": "uni.chooseImage({sourceType:['camera']})",
                "manifest.json": {"app-plus": {"distribute": {"android": {"permissions": ["android.permission.CAMERA"]}}}},
                "privacy-policy.txt": "我们会在拍照上传头像时使用相机权限。",
            }
        )
        self.addCleanup(temp.cleanup)

        result = audit_privacy.audit_project(root)

        self.assertIn(("camera", "aligned"), self.states(result))

    def test_declared_unused_for_unused_permission(self):
        temp, root = self.make_project(
            {
                "src/app.js": "console.log('hello')",
                "manifest.json": {"app-plus": {"distribute": {"android": {"permissions": ["android.permission.RECORD_AUDIO"]}}}},
                "privacy.md": "我们会使用麦克风。",
            }
        )
        self.addCleanup(temp.cleanup)

        result = audit_privacy.audit_project(root)

        self.assertIn(("microphone", "declared-unused"), self.states(result))

    def test_dependency_and_pre_consent_sdk_initialization_need_manual_review(self):
        temp, root = self.make_project(
            {
                "package.json": {"dependencies": {"umeng-sdk": "1.0.0"}},
                "src/main.js": "import umeng from 'umeng-sdk'; umeng.init('x'); createApp(App).mount('#app')",
                "privacy.md": "我们使用友盟统计进行数据分析。",
            }
        )
        self.addCleanup(temp.cleanup)

        result = audit_privacy.audit_project(root)

        self.assertTrue(any(item["state"] == "manual-review" and "SDK" in item["summary"] for item in result["findings"]))

    def test_ipa_and_hap_artifacts_extract_privacy_evidence(self):
        temp, root = self.make_project({"manifest.json": {}, "privacy.md": "隐私政策"})
        self.addCleanup(temp.cleanup)
        ipa = root / "demo.ipa"
        hap = root / "entry.hap"
        with zipfile.ZipFile(ipa, "w") as zf:
            info = plistlib.dumps({"NSCameraUsageDescription": "拍照上传头像"})
            zf.writestr("Payload/Demo.app/Info.plist", info)
        with zipfile.ZipFile(hap, "w") as zf:
            zf.writestr("module.json", json.dumps({"requestPermissions": [{"name": "ohos.permission.LOCATION"}]}))

        result = audit_privacy.audit_project(root, artifacts=[ipa, hap])
        artifact_text = json.dumps(result["evidence"]["artifacts"], ensure_ascii=False)

        self.assertIn("NSCameraUsageDescription", artifact_text)
        self.assertIn("ohos.permission.LOCATION", artifact_text)

    def test_apk_without_tooling_is_manual_review(self):
        temp, root = self.make_project({"manifest.json": {}, "privacy.md": "隐私政策"})
        self.addCleanup(temp.cleanup)
        apk = root / "app.apk"
        apk.write_bytes(b"not a real apk fixture")

        result = audit_privacy.audit_project(root, artifacts=[apk])

        self.assertTrue(any(item["state"] == "manual-review" and "APK" in item["summary"] for item in result["findings"]))


if __name__ == "__main__":
    unittest.main()
