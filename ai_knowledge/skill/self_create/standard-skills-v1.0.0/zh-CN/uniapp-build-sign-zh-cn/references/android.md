# Android APK/AAB 打包

目标为 Android 发布打包、签名、APK/AAB 选择或商店包体检查时使用。

## 必需事实

- `manifest.json` 中的应用名称、uni-app id、Android 包名、`versionName` 和 `versionCode`。
- 目标商店。Google Play 通常要求 AAB；很多国内商店接受 APK，且可能有自己的加固/签名检查。
- 签名模式：本地、HBuilderX 云打包、CI 或商店提供的重签流程。
- Keystore 路径、别名、证书指纹和有效期。不得要求或打印密码。

## 工作流

1. 运行预检脚本并检查 Android 包名/版本字段。
2. 按目标商店决定包体类型。对商店专属要求记录证据和来源日期。
3. 验证发布签名。使用证书指纹或工具输出，不使用密码值。
4. 确认发布模式、最低/目标 SDK、ABI 选择、应用图标/名称、原生隐私提示、隐私政策 URL 和权限清单。
5. 使用 `references/artifact-verification.md` 验证生成的 APK/AAB。

## 常见阻塞

- 包名与商店控制台注册信息不同。
- `manifest.json` 没有显式包名，只能从 HBuilderX 云打包记录或最终 APK/AAB 得知。
- 版本代码未高于最近提交版本。
- 使用调试证书、包体未签名或缺少 v2/v3/v4 签名证据。
- 插件/原生构建注入后出现隐私敏感权限。
- `targetSdkVersion` 落后于商店要求；新版本发布前核验当前目标 API 要求。

## 成熟项目检查

- 比较隐私披露前，将 Android 权限 XML 字符串规范化为权限名称。
- 发布包显式配置 `abiFilters`；同时支持 32/64 位时通常包含 `armeabi-v7a` 和 `arm64-v8a`。
- 存在 `androidPrivacy.json` 时，检查 `prompt`、政策链接、`disagreeMode.loadNativePlugins`，以及原生插件是否在同意前加载。
- 将 `unpackage/res/icons/...` 引用视为生成路径候选。打包前验证生成资源，但不得仅因干净检出中缺少 `unpackage` 就判定源码预检失败。

提交前重新核验 Android、Google Play 和各国内商店的最新官方发布要求。
