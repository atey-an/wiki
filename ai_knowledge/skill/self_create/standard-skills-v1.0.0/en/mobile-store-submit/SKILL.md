---
name: mobile-store-submit
description: Use when preparing or coordinating mobile app submission materials for Apple App Store, Google Play, Huawei, Xiaomi, OPPO, vivo, Honor, Tencent MyApp, or other app stores, including metadata, privacy forms, test accounts, qualifications, artifacts, staged rollout, and submission readiness.
---

# Mobile Store Submit

Prepare app-store submissions with per-store evidence. Do not submit, publish, or change console state unless the user explicitly authorizes that exact action.

## Start

1. Collect app facts: app name, category, package/bundle IDs, version, target countries/regions, user-account flows, paid content, UGC, social features, regulated content, minors, ads, push, payments, and required stores.
2. Confirm build and privacy gates. Use `uniapp-build-sign` for artifacts and `mobile-privacy-audit` for privacy readiness when evidence is missing.
3. Load `references/submission-matrix.md`, then load only the store files requested by the user.
4. For every store, verify current official docs and console UI before final advice. Record source title, URL, source update date when available, and check timestamp.

## Store References

| Store | Reference |
| --- | --- |
| Apple App Store | `references/apple.md` |
| Google Play | `references/google-play.md` |
| Huawei AppGallery | `references/huawei.md` |
| Xiaomi | `references/xiaomi.md` |
| OPPO | `references/oppo.md` |
| vivo | `references/vivo.md` |
| Honor | `references/honor.md` |
| Tencent MyApp | `references/tencent.md` |

## Common Inventory

Prepare one shared inventory, then add store deltas:

- Artifact evidence: path, hash, identifier, version, signing state, target platform.
- Listing: app name, subtitle/brief, description, keywords, icon, screenshots, feature graphic/video if required.
- Privacy: policy URL, in-app policy entry, permission purposes, SDK list, data safety/privacy nutrition forms.
- Account access: reviewer test account, paid feature access, demo steps, deletion flow for apps with accounts.
- Compliance: ICP/telecom/finance/medical/game/news/audio-video/copyright qualifications when applicable.
- Contact: developer name, email, phone, address, support URL, complaint channel.
- Release plan: regions, rollout percentage, phased release, forced update policy, rollback criteria.

## Output

Use these headings in order:

1. `结论`: readiness by store and version.
2. `证据`: artifacts, console state, official sources, timestamps, and supplied materials.
3. `影响`: stores, target users, regulated features, and release gates.
4. `整改`: missing materials or console actions by dependency order.
5. `验证`: how to prove each store is ready or submitted.
6. `未知项`: missing business/category/rule facts and why they matter.
