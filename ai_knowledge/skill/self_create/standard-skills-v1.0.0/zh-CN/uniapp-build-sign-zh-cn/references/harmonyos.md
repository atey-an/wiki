# HarmonyOS HAP 与 App Pack

目标为 HarmonyOS HAP/App Pack 打包、签名、Bundle 名、版本管理或 AppGallery 发布就绪时使用。

## 必需事实

- HarmonyOS 项目类型、Bundle 名、版本代码/名称、模块清单和目标设备类型。
- 签名证书/Profile 路径和 AppGallery Connect 应用身份。
- HarmonyOS 配置文件和最终包体中的权限与隐私声明。
- 项目包含自定义 HarmonyOS 原生配置目录时，检查 `app-harmony.distribute`、`harmony-configs/build-profile.json5` 和 `harmony-configs/entry/src/main/module.json5`。

## 工作流

1. 运行预检并识别 HarmonyOS Bundle 名/版本字段。
2. 确认请求的构建路径可使用 DevEco Studio 或 CI 工具。
3. 仅通过安全元数据验证签名材料：证书/Profile 名称、指纹、过期时间和应用绑定。
4. 为目标设备类型和分发通道构建发布 HAP/App Pack。
5. 验证包体身份、签名、模块清单、权限和隐私声明。

## 常见阻塞

- Bundle 名与 AppGallery Connect 不一致。
- 使用调试签名或缺少发布 Profile。
- 签名密码嵌入 `manifest.json` 或已提交配置。将其迁移到受保护的本地/CI 密钥，并轮换已暴露凭据。
- 证书/Profile 使用只在某台开发机有效的绝对路径。
- 设备类型或模块打包与商店详情不同。
- 原生模块新增权限未在隐私材料中披露。

## 成熟项目检查

- 解析 JSON5 风格的 HarmonyOS 配置文件，包括尾随逗号。
- 将 `app-harmony.distribute.bundleName` 与 AppGallery Connect 和最终 HAP/App Pack 身份对比。
- 对比 `queryScheme`、`actions` 和 `module.json5` 的 Ability Skills，确保微信、支付和深链回调在打包后有效。
- 确认 `module.json5` 中的 `requestPermissions`，不能只看 uni-app 模块隐含权限。
- 确认发布 Build Profile 启用预期混淆和产品/签名 Profile 映射。

提交前重新核验 HarmonyOS 和 AppGallery Connect 最新官方要求。
