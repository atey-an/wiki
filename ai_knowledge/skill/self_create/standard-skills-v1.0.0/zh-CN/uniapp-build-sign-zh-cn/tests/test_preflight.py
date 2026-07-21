import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SKILL_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_DIR))

from scripts import preflight


class PreflightTests(unittest.TestCase):
    def make_project(self, manifest):
        temp = tempfile.TemporaryDirectory()
        root = Path(temp.name)
        (root / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
        return temp, root

    def test_valid_manifest_extracts_identifiers_and_versions(self):
        temp, root = self.make_project(
            {
                "id": "__UNI__123456",
                "name": "Demo",
                "versionName": "1.2.3",
                "versionCode": "123",
                "app-plus": {
                    "distribute": {
                        "android": {"packagename": "com.example.demo"},
                        "ios": {"appid": "com.example.demo.ios"},
                    }
                },
                "harmony": {"bundleName": "com.example.demo.hm"},
            }
        )
        self.addCleanup(temp.cleanup)

        result = preflight.inspect_project(root)

        self.assertEqual(result["manifest"]["status"], "found")
        self.assertEqual(result["identity"]["uni_app_id"], "__UNI__123456")
        self.assertEqual(result["identity"]["name"], "Demo")
        self.assertEqual(result["versions"]["versionName"], "1.2.3")
        self.assertEqual(result["android"]["package"], "com.example.demo")
        self.assertEqual(result["ios"]["bundle_id"], "com.example.demo.ios")
        self.assertEqual(result["harmonyos"]["bundle_name"], "com.example.demo.hm")

    def test_missing_manifest_is_blocker(self):
        with tempfile.TemporaryDirectory() as temp:
            result = preflight.inspect_project(temp)
        self.assertEqual(result["manifest"]["status"], "missing")
        self.assertIn("manifest.json", result["blockers"][0]["message"])

    def test_invalid_json_is_blocker(self):
        with tempfile.TemporaryDirectory() as temp:
            Path(temp, "manifest.json").write_text("{bad json", encoding="utf-8")
            result = preflight.inspect_project(temp)
        self.assertEqual(result["manifest"]["status"], "invalid-json")
        self.assertTrue(result["blockers"])

    def test_redacts_secret_values_from_native_config(self):
        temp, root = self.make_project(
            {
                "name": "Secret Demo",
                "app-plus": {
                    "distribute": {
                        "android": {
                            "keystore": "release.keystore",
                            "storePassword": "super-secret",
                            "keyPassword": "super-secret-too",
                        }
                    }
                },
            }
        )
        self.addCleanup(temp.cleanup)

        result = preflight.inspect_project(root)
        rendered = json.dumps(result, ensure_ascii=False)

        self.assertIn("[REDACTED]", rendered)
        self.assertNotIn("super-secret", rendered)

    def test_detect_tools_marks_ios_local_signing_unavailable_on_windows(self):
        with mock.patch("platform.system", return_value="Windows"), mock.patch("shutil.which", return_value=None):
            tools = preflight.detect_tools()

        self.assertEqual(tools["host"]["os"], "Windows")
        self.assertEqual(tools["ios_local_archive"]["status"], "unavailable")
        self.assertIn("macOS", tools["ios_local_archive"]["reason"])

    def test_hbuilderx_jsonc_manifest_extracts_release_configuration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "manifest.json").write_text(
                """
                {
                  "name": "名钓九洲",
                  "appid": "__UNI__ED2D308",
                  "versionName": "1.1.3",
                  "versionCode": 113,
                  /* HBuilderX writes JSONC-style comments */
                  "app-plus": {
                    "modules": {
                      "Maps": {},
                      "Payment": {},
                      "Camera": {},
                    },
                    "distribute": {
                      "android": {
                        "permissions": [
                          "<uses-permission android:name=\\"android.permission.CAMERA\\"/>",
                          "<uses-permission android:name=\\"android.permission.ACCESS_FINE_LOCATION\\"/>",
                        ],
                        "schemes": "mingdiao",
                        "targetSdkVersion": 30,
                        "abiFilters": ["armeabi-v7a", "arm64-v8a"],
                      },
                      "ios": {
                        "urltypes": "mingdiao",
                        "privacyDescription": {
                          "NSCameraUsageDescription": "用于扫码",
                          "NSLocationWhenInUseUsageDescription": "用于附近功能",
                        },
                      },
                      "sdkConfigs": {
                        "maps": {"tencent": {"key": "map-secret-key"}},
                      }
                    }
                  },
                  "app-harmony": {
                    "distribute": {
                      "bundleName": "dc.mingdiao.top",
                      "queryScheme": ["weixin", "mingdiao"],
                      "signingConfigs": {
                        "release": {
                          "keyAlias": "release",
                          "keyPassword": "secret-pass",
                          "storeFile": "D:/cert/release.p12",
                          "storePassword": "secret-store"
                        }
                      },
                      "icons": {"foreground": "static/app_icon.png"}
                    }
                  },
                }
                """,
                encoding="utf-8",
            )
            (root / "static").mkdir()
            (root / "static" / "app_icon.png").write_bytes(b"png")

            result = preflight.inspect_project(root)
            rendered = json.dumps(result, ensure_ascii=False)

        self.assertEqual(result["manifest"]["status"], "found-jsonc")
        self.assertEqual(result["identity"]["uni_app_id"], "__UNI__ED2D308")
        self.assertEqual(result["android"]["target_sdk_version"], 30)
        self.assertEqual(result["android"]["abi_filters"], ["armeabi-v7a", "arm64-v8a"])
        self.assertIn("android.permission.CAMERA", result["android"]["permission_names"])
        self.assertIn("Maps", result["app_plus_modules"])
        self.assertIn("NSCameraUsageDescription", result["ios"]["privacy_usage_descriptions_present"])
        self.assertEqual(result["harmonyos"]["bundle_name"], "dc.mingdiao.top")
        self.assertIn("release", result["harmonyos"]["signing_config_names"])
        self.assertTrue(result["harmonyos"]["signing_secrets_embedded"])
        self.assertTrue(any(item["code"] == "signing-secrets-in-manifest" for item in result["warnings"]))
        self.assertNotIn("secret-pass", rendered)
        self.assertNotIn("secret-store", rendered)
        self.assertNotIn("map-secret-key", rendered)

    def test_reads_external_harmony_configs_and_icon_references(self):
        temp, root = self.make_project(
            {
                "app-harmony": {
                    "distribute": {
                        "bundleName": "dc.demo",
                        "icons": {"foreground": "static/app_icon.png", "background": "static/missing.png"},
                    }
                }
            }
        )
        self.addCleanup(temp.cleanup)
        module_path = root / "harmony-configs" / "entry" / "src" / "main"
        module_path.mkdir(parents=True)
        (module_path / "module.json5").write_text(
            """
            {
              "module": {
                "deviceTypes": ["phone", "tablet"],
                "requestPermissions": [
                  {"name": "ohos.permission.INTERNET"},
                  {"name": "ohos.permission.LOCATION", "reason": "$string:location_reason"},
                ],
                "querySchemes": ["weixin", "wxopensdk"],
              }
            }
            """,
            encoding="utf-8",
        )
        (root / "static").mkdir()
        (root / "static" / "app_icon.png").write_bytes(b"png")

        result = preflight.inspect_project(root)

        self.assertEqual(result["harmonyos"]["external_config"]["status"], "found")
        self.assertEqual(result["harmonyos"]["external_config"]["device_types"], ["phone", "tablet"])
        self.assertIn("ohos.permission.LOCATION", result["harmonyos"]["external_config"]["request_permissions"])
        self.assertTrue(any(item["status"] == "missing" and item["path"].endswith("static/missing.png") for item in result["asset_references"]))
        self.assertTrue(any(item["code"] == "android-package-missing" for item in result["warnings"]))
        self.assertTrue(any(item["code"] == "ios-bundle-id-missing" for item in result["warnings"]))


if __name__ == "__main__":
    unittest.main()
