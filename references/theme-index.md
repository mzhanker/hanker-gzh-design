# 主题索引与选择决策表

CMS 排版共 **12 套主题**：上游经典六套（完整组件库）+ 伽观原创六套（`cms-themes/`）。

## 自动模式（默认）

判定 `genre` → 读 [`references/cms-themes/theme-index.md`](cms-themes/theme-index.md) 映射表 → 选用伽观六套之一。

## 手动模式

用户指定 `theme` id 时直接用对应组件库（经典或伽观均可）。

### 经典六套（上游完整库 · AGPL）

| 主题 | theme id | 组件库 |
|------|----------|--------|
| 摸鱼绿 | `moyu-green` | `references/theme-moyu-green.md` |
| 红白色系 | `red-white` | `references/theme-red-white.md` |
| 石墨极简风 | `graphite-minimal` | `references/theme-graphite-minimal.md` |
| 留白禅意风 | `zen-whitespace` | `references/theme-zen-whitespace.md` |
| 摸鱼票据风 | `moyu-ticket` | `references/theme-moyu-ticket.md` |
| 橄榄手记 | `olive-journal` | `references/theme-olive-journal.md` |

### 伽观 CMS 六套（原创）

| 主题 | theme id | 组件库 |
|------|----------|--------|
| 青简 | `qingjian` | `references/cms-themes/theme-qingjian.md` |
| 赤论 | `chilun` | `references/cms-themes/theme-chilun.md` |
| 素砚 | `suyan` | `references/cms-themes/theme-suyan.md` |
| 空山 | `kongshan` | `references/cms-themes/theme-kongshan.md` |
| 票贴 | `piaotie` | `references/cms-themes/theme-piaotie.md` |
| 墨橙札 | `mocheng` | `references/cms-themes/theme-mocheng.md` |

体裁 → 伽观主题映射见 `cms-themes/theme-index.md`。

代码块/图片：`references/common-components.md`（主色换当前主题主色）。

## 新主题登记

伽观原创：写入 `references/cms-themes/theme-{id}.md`，登记 `cms-themes/theme-index.md`。  
经典风格扩展：写入 `references/theme-{id}.md`，登记本表。

跑 `python3 scripts/component_lint.py .` 确认 0 ERROR。
