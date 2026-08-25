# 伽观 CMS 主题索引（6 套原创）

CMS **自动模式**读本表：先判定 `genre`，再映射到下列 6 套之一。

**手动模式**还可选用上游经典六套（摸鱼绿等），见 [`references/theme-index.md`](../theme-index.md)（共 12 套）。

每个主题英文 id = 文件名 `theme-{id}.md` 中的 `{id}`。

## 六套主题

| 主题 | 主色 | 气质 | 组件库 | 正文下划线 CSS |
|------|------|------|--------|---------------|
| 青简 | `#0D9488` | 信息流、步骤与清单 | `references/cms-themes/theme-qingjian.md` | `border-bottom:2px solid #5EEAD4;font-weight:600;` |
| 赤论 | `#DC2626` | 观点、快讯与力量感 | `references/cms-themes/theme-chilun.md` | `border-bottom:2px solid #FECACA;font-weight:600;` |
| 素砚 | `#52525B` | 专业、科技与极简 | `references/cms-themes/theme-suyan.md` | `border-bottom:2px solid #A1A1AA;font-weight:600;` |
| 空山 | `#4A5D52` | 随笔、书评与慢读 | `references/cms-themes/theme-kongshan.md` | `border-bottom:2px solid #B5C8BC;font-weight:600;` |
| 票贴 | `#059669` | 对比、测评与票据感 | `references/cms-themes/theme-piaotie.md` | `border-bottom:2px solid #A7F3D0;font-weight:600;` |
| 墨橙札 | `#1E1F23` | 案例、访谈与内刊 | `references/cms-themes/theme-mocheng.md` | `border-bottom:2px solid #FDBA74;font-weight:600;` |

## 体裁 → 主题（自动）

| genre | theme | 主题名 | 组件库 | 正文下划线 CSS |
|-------|-------|--------|--------|---------------|
| 教程 | qingjian | 青简 | `references/cms-themes/theme-qingjian.md` | `border-bottom:2px solid #5EEAD4;font-weight:600;` |
| 盘点 | qingjian | 青简 | `references/cms-themes/theme-qingjian.md` | `border-bottom:2px solid #5EEAD4;font-weight:600;` |
| 观点 | chilun | 赤论 | `references/cms-themes/theme-chilun.md` | `border-bottom:2px solid #FECACA;font-weight:600;` |
| 访谈 | mocheng | 墨橙札 | `references/cms-themes/theme-mocheng.md` | `border-bottom:2px solid #FDBA74;font-weight:600;` |
| 数据复盘 | qingjian | 青简 | `references/cms-themes/theme-qingjian.md` | `border-bottom:2px solid #5EEAD4;font-weight:600;` |
| 随笔 | kongshan | 空山 | `references/cms-themes/theme-kongshan.md` | `border-bottom:2px solid #B5C8BC;font-weight:600;` |
| 案例 | mocheng | 墨橙札 | `references/cms-themes/theme-mocheng.md` | `border-bottom:2px solid #FDBA74;font-weight:600;` |
| 测评 | piaotie | 票贴 | `references/cms-themes/theme-piaotie.md` | `border-bottom:2px solid #A7F3D0;font-weight:600;` |
| 清单 | qingjian | 青简 | `references/cms-themes/theme-qingjian.md` | `border-bottom:2px solid #5EEAD4;font-weight:600;` |
| 方法论 | qingjian | 青简 | `references/cms-themes/theme-qingjian.md` | `border-bottom:2px solid #5EEAD4;font-weight:600;` |
| 快讯 | chilun | 赤论 | `references/cms-themes/theme-chilun.md` | `border-bottom:2px solid #FECACA;font-weight:600;` |
| 人物故事 | mocheng | 墨橙札 | `references/cms-themes/theme-mocheng.md` | `border-bottom:2px solid #FDBA74;font-weight:600;` |
| 书评 | kongshan | 空山 | `references/cms-themes/theme-kongshan.md` | `border-bottom:2px solid #B5C8BC;font-weight:600;` |
| 产品发布 | suyan | 素砚 | `references/cms-themes/theme-suyan.md` | `border-bottom:2px solid #A1A1AA;font-weight:600;` |
| FAQ | qingjian | 青简 | `references/cms-themes/theme-qingjian.md` | `border-bottom:2px solid #5EEAD4;font-weight:600;` |
| 对比评测 | piaotie | 票贴 | `references/cms-themes/theme-piaotie.md` | `border-bottom:2px solid #A7F3D0;font-weight:600;` |
| 年报 | mocheng | 墨橙札 | `references/cms-themes/theme-mocheng.md` | `border-bottom:2px solid #FDBA74;font-weight:600;` |
| 社论 | chilun | 赤论 | `references/cms-themes/theme-chilun.md` | `border-bottom:2px solid #FECACA;font-weight:600;` |
| 生活方式 | kongshan | 空山 | `references/cms-themes/theme-kongshan.md` | `border-bottom:2px solid #B5C8BC;font-weight:600;` |
| 踩坑 | qingjian | 青简 | `references/cms-themes/theme-qingjian.md` | `border-bottom:2px solid #5EEAD4;font-weight:600;` |

## 规则

- 自动：`theme` 回传上表 `theme` 列（如 `qingjian`）。
- 手动：用户指定主题 id 时直接用对应行组件库。
- 代码块/图片：`references/common-components.md`，主色换当前主题主色。
- 同一篇只用一套主题。
