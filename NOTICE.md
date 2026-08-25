# NOTICE — gzh-design

Based on [gzh-design-skill](https://github.com/isjiamu/gzh-design-skill)

Copyright (C) 2026 甲木 (Jiamu) × 摸鱼小李 (Moyu Xiaoli)

The files in this repository (including `SKILL.md`, `references/`, `scripts/`,
and `docs/`) are **vendored and adapted** for 伽观·创作 CMS（微信公众号排版：
`cms_format_agent` + `SaveFormatResult`）.

Public fork: https://github.com/mzhanker/hanker-gzh-design

## License

**GNU Affero General Public License v3.0 (AGPL-3.0)**

Full license text: [LICENSE](./LICENSE) in this directory.

Key obligations when you modify and offer this software over a network
(see LICENSE §13 — Remote Network Interaction):

1. Keep copyright and license notices.
2. Release modified corresponding source under AGPL-3.0 (or a compatible license).
3. Offer users who interact with the modified version remotely a way to
   obtain the corresponding source at no charge.

## Upstream

| Item | Value |
|------|-------|
| Project | gzh-design-skill |
| URL | https://github.com/isjiamu/gzh-design-skill |
| Authors | 甲木 (Jiamu) × 摸鱼小李 (Moyu Xiaoli) |
| License | AGPL-3.0 |

## 伽观修改摘要（Corresponding Source 范围）

本仓库相对上游的修改/增补部分，与上游一并受 AGPL-3.0 约束：

| 路径 | 说明 |
|------|------|
| `references/cms-themes/` | **伽观原创** CMS 六套主题（HTML 组件库 + 体裁映射索引） |
| `references/genre/` | 已弃用：旧 20 套体裁薄主题（保留仅供历史对照） |
| `references/theme-index.md` | CMS 十二套选题规则（经典六套 + 伽观六套） |
| `scripts/gen_cms_themes.py` | 六套 CMS 主题生成脚本 |
| `NOTICE.md` | 本说明 |

未修改的上游文件（经典主题组件库、校验脚本等）仍保留原作者版权声明。

伽观 CMS 集成层（不在本 skill 仓库内，与主应用一并发布）：

- `cms_format.py` — 排版用户提示与 skill 种子路径
- `cms_format_agent_prompt.md` — 排版智能体 harness
- `format.ts` — 排版主题选项
- `save_format.py` — `SaveFormatResult` 落库与保真校验

## 获取对应源码（AGPL §13）

- **本仓库**：https://github.com/mzhanker/hanker-gzh-design
- **上游未修改部分**：https://github.com/isjiamu/gzh-design-skill

商用闭源集成或不愿承担 AGPL 义务时，请向上游作者申请单独授权（见上游 README「共创」说明）。
