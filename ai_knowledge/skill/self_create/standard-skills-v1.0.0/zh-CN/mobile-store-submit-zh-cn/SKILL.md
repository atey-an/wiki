---
name: mobile-store-submit-zh-cn
description: 用于准备或协调 Apple App Store、Google Play、华为、小米、OPPO、vivo、荣耀、腾讯应用宝等商店的移动应用上架材料，包括元数据、隐私表单、测试账号、资质、包体、分阶段发布和提交就绪检查。
---

# 移动应用商店上架

按商店准备带证据的上架材料。除非用户明确授权具体操作，否则不得提交、发布或更改控制台状态。

## 开始

1. 收集应用事实：应用名称、分类、包名/Bundle ID、版本、目标国家/地区、用户账户流程、付费内容、UGC、社交功能、受监管内容、未成年人、广告、推送、支付和目标商店。
2. 确认构建和隐私门禁。缺少证据时，包体使用 `uniapp-build-sign-zh-cn`，隐私就绪使用 `mobile-privacy-audit-zh-cn`。
3. 加载 `references/submission-matrix.md`，然后只加载用户要求的商店文件。
4. 对每个商店，在给出最终建议前核验最新官方文档和控制台界面。记录来源标题、URL、可获取的来源更新时间和核验时间戳。

## 商店参考

| 商店 | 参考文件 |
| --- | --- |
| Apple App Store | `references/apple.md` |
| Google Play | `references/google-play.md` |
| Huawei AppGallery | `references/huawei.md` |
| Xiaomi | `references/xiaomi.md` |
| OPPO | `references/oppo.md` |
| vivo | `references/vivo.md` |
| Honor | `references/honor.md` |
| Tencent MyApp | `references/tencent.md` |

## 通用材料清单

先准备一套共享清单，再补充各商店差异：

- 包体证据：路径、哈希、标识符、版本、签名状态、目标平台。
- 商店详情：应用名称、副标题/简介、描述、关键词、图标、截图，以及需要时的宣传图/视频。
- 隐私：政策 URL、应用内政策入口、权限用途、SDK 清单、数据安全/隐私标签表单。
- 账户访问：审核测试账号、付费功能访问、演示步骤、存在账户时的注销流程。
- 合规：适用时的 ICP、电信、金融、医疗、游戏、新闻、音视频、著作权资质。
- 联系方式：开发者名称、邮箱、电话、地址、支持 URL、投诉渠道。
- 发布计划：地区、发布比例、分阶段发布、强制更新政策、回滚条件。

## 输出

按顺序使用以下标题：

1. `结论`：按商店和版本说明就绪状态。
2. `证据`：包体、控制台状态、官方来源、时间戳和已提供材料。
3. `影响`：商店、目标用户、受监管功能和发布门禁。
4. `整改`：按依赖顺序列出缺失材料或控制台操作。
5. `验证`：证明各商店已就绪或已提交的方法。
6. `未知项`：缺失的业务、分类或规则事实及其影响。
