# -*- coding: utf-8 -*-
"""Generate 6 distinct 伽观 CMS themes (original layouts, not upstream gzh-design).

Run: python scripts/gen_cms_themes.py
Output: references/cms-themes/theme-*.md + theme-index.md
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "references" / "cms-themes"

# id, cn_name, primary, light, under, accent, vibe, layout_note
THEMES = [
    (
        "qingjian",
        "青简",
        "#0D9488",
        "#CCFBF1",
        "#5EEAD4",
        "#115E59",
        "信息流、步骤与清单",
        "左竖条章节 + 圆角信息卡叠放",
    ),
    (
        "chilun",
        "赤论",
        "#DC2626",
        "#FEF2F2",
        "#FECACA",
        "#991B1B",
        "观点、快讯与力量感",
        "红标编号 + 宽引言带 + 金句横条",
    ),
    (
        "suyan",
        "素砚",
        "#52525B",
        "#F4F4F5",
        "#A1A1AA",
        "#27272A",
        "专业、科技与极简",
        "纯线框分区 + 小号全大写标签",
    ),
    (
        "kongshan",
        "空山",
        "#4A5D52",
        "#F0F4F2",
        "#B5C8BC",
        "#2F3D36",
        "随笔、书评与慢读",
        "大留白 + 居中摘录 + 细线分隔",
    ),
    (
        "piaotie",
        "票贴",
        "#059669",
        "#ECFDF5",
        "#A7F3D0",
        "#047857",
        "对比、测评与票据感",
        "虚线票根框 + 角标印章条",
    ),
    (
        "mocheng",
        "墨橙札",
        "#1E1F23",
        "#FFF7ED",
        "#FDBA74",
        "#ED7B2F",
        "案例、访谈与内刊",
        "墨黑章头带 + 橙线摘要框",
    ),
]

GENRE_MAP = [
    ("教程", "qingjian"),
    ("盘点", "qingjian"),
    ("观点", "chilun"),
    ("访谈", "mocheng"),
    ("数据复盘", "qingjian"),
    ("随笔", "kongshan"),
    ("案例", "mocheng"),
    ("测评", "piaotie"),
    ("清单", "qingjian"),
    ("方法论", "qingjian"),
    ("快讯", "chilun"),
    ("人物故事", "mocheng"),
    ("书评", "kongshan"),
    ("产品发布", "suyan"),
    ("FAQ", "qingjian"),
    ("对比评测", "piaotie"),
    ("年报", "mocheng"),
    ("社论", "chilun"),
    ("生活方式", "kongshan"),
    ("踩坑", "qingjian"),
]


def _shared_footer(primary: str, under: str) -> str:
    return f"""
## 组件 — 签名区

```html
<section style="margin:36px 0 8px;padding-top:18px;border-top:1px solid {under};">
  <p style="margin:0 0 8px;font-size:14px;color:#4B5563;line-height:1.75;"><span leaf="">{{{{简介}}}}</span></p>
  <p style="margin:0;font-size:13px;color:#9CA3AF;line-height:1.7;"><span leaf="">如果你觉得今天这篇有收获，欢迎点赞、在看、转发三连，我们下篇见</span></p>
</section>
```

## 完整文章模板骨架

1. 开篇组件（见本主题「开篇」）
2. 各 `##` 章：章节组件 → 正文 / 引用 / 要点 / 通用库代码与图
3. 签名区

## 文章类型 → 组件组合配方

| 类型 | 核心组合 | 点缀 |
|------|---------|------|
| 通用 | 开篇 + 章节 + 正文 | 引用、要点卡、通用库 |

## Markdown → 组件映射

| Markdown | 组件 |
|----------|------|
| `# 标题` | 公众号外标题，不进 HTML |
| 开头 `>` | 开篇或引用组件 |
| `##` | 章节组件 |
| `###` | 小节组件（若有） |
| 正文段 | 正文组件 |
| `**x**` | 主色加粗 |
| `==x==` | 浅底高亮 |
| 下划线短语 | 下划线 CSS |
| ` ``` ` | common-components 代码块 |
| `![alt](url)` | common-components 图片 |

正文下划线 CSS（权威）：`border-bottom:2px solid {under};font-weight:600;`
"""


def render_qingjian(t: tuple) -> str:
    tid, name, p, light, under, accent, vibe, note = t
    return f"""# 公众号排版组件库 —— {name}

> **伽观 CMS 原创主题**（`{tid}`）。{vibe}。版式特征：{note}。
> 代码块/图片读 `references/common-components.md`（主色 `{p}`）。

---

## 设计变量

主色 `{p}` | 浅底 `{light}` | 下划线 `{under}` | 深字 `{accent}`

---

## 开篇 — 顶栏导读条

```html
<section style="margin:0 0 26px;padding:16px 18px;background:linear-gradient(135deg,{light} 0%,#ffffff 100%);border-radius:14px;border:1px solid {under};">
  <p style="margin:0 0 6px;font-size:11px;letter-spacing:3px;color:{p};font-weight:800;"><span leaf="">READ · 导读</span></p>
  <p style="margin:0;font-size:15px;color:#374151;line-height:1.75;"><span leaf="">{{{{导语或首段精华}}}}</span></p>
</section>
```

## 章节 — 左轨圆标

```html
<section style="margin:28px 0 14px;display:flex;align-items:flex-start;">
  <section style="flex-shrink:0;width:36px;height:36px;margin-right:12px;border-radius:50%;background:{p};text-align:center;line-height:36px;">
    <span style="font-size:13px;font-weight:800;color:#fff;"><span leaf="">{{{{编号}}}}</span></span>
  </section>
  <section style="flex:1;border-left:3px solid {light};padding-left:14px;">
    <p style="margin:0 0 4px;font-size:11px;color:{p};font-weight:700;letter-spacing:1px;"><span leaf="">{{{{中文小标签}}}}</span></p>
    <p style="margin:0;font-size:18px;font-weight:800;color:#111827;line-height:1.35;"><span leaf="">{{{{章节标题}}}}</span></p>
  </section>
</section>
```

## 正文

```html
<p style="margin:0 0 14px;font-size:15px;color:#374151;line-height:1.85;"><span leaf="">段落文字。</span></p>
```

## 要点卡（清单/步骤）

```html
<section style="margin:0 0 12px;padding:12px 14px;background:#fff;border:1px solid {under};border-radius:10px;box-shadow:0 2px 8px rgba(0,0,0,0.04);">
  <p style="margin:0 0 4px;font-size:12px;font-weight:700;color:{p};"><span leaf="">{{{{要点标签}}}}</span></p>
  <p style="margin:0;font-size:14px;color:#374151;line-height:1.75;"><span leaf="">{{{{要点正文}}}}</span></p>
</section>
```

## 引用

```html
<section style="margin:0 0 16px;padding:12px 14px;background:{light};border-radius:8px;border-left:4px solid {p};">
  <p style="margin:0;font-size:14px;color:{accent};line-height:1.75;"><span leaf="">引用内容</span></p>
</section>
```
{_shared_footer(p, under)}
"""


def render_chilun(t: tuple) -> str:
    tid, name, p, light, under, accent, vibe, note = t
    return f"""# 公众号排版组件库 —— {name}

> **伽观 CMS 原创主题**（`{tid}`）。{vibe}。版式特征：{note}。

---

## 设计变量

主色 `{p}` | 浅底 `{light}` | 下划线 `{under}` | 深字 `{accent}`

---

## 开篇 — 赤色引言带

```html
<section style="margin:0 0 30px;padding:20px 22px;background:#fff;border-top:4px solid {p};border-bottom:1px solid {under};box-shadow:0 8px 24px -12px rgba(220,38,38,0.15);">
  <p style="margin:0;font-size:16px;color:#1F2937;line-height:1.9;font-weight:600;"><span leaf="">{{{{金句引言}}}}</span></p>
</section>
```

## 章节 — 红底方标

```html
<section style="margin:32px 0 16px;">
  <section style="display:flex;align-items:center;margin-bottom:10px;">
    <span style="display:inline-block;padding:4px 10px;background:{p};color:#fff;font-size:12px;font-weight:800;letter-spacing:1px;margin-right:10px;"><span leaf="">{{{{编号}}}}</span></span>
    <span style="font-size:11px;color:{accent};font-weight:700;letter-spacing:2px;"><span leaf="">{{{{中文小标签}}}}</span></span>
  </section>
  <p style="margin:0;font-size:20px;font-weight:800;color:#111827;line-height:1.35;"><span leaf="">{{{{章节标题}}}}</span></p>
  <section style="margin-top:12px;height:3px;background:linear-gradient(90deg,{p},{light});font-size:0;line-height:0;overflow:hidden;"><span leaf=""><br></span></section>
</section>
```

## 正文

```html
<p style="margin:0 0 16px;font-size:15px;color:#374151;line-height:1.85;"><span leaf="">段落。</span></p>
```

## 金句横条

```html
<section style="margin:20px 0;padding:16px 18px;background:{light};border-left:5px solid {p};">
  <p style="margin:0;font-size:15px;color:{accent};font-weight:700;line-height:1.8;"><span leaf="">「核心观点句」</span></p>
</section>
```

## 引用

```html
<p style="margin:0 0 16px;padding-left:14px;border-left:2px solid {under};font-size:14px;color:#6B7280;line-height:1.8;"><span leaf="">次要引用</span></p>
```
{_shared_footer(p, under)}
"""


def render_suyan(t: tuple) -> str:
    tid, name, p, light, under, accent, vibe, note = t
    return f"""# 公众号排版组件库 —— {name}

> **伽观 CMS 原创主题**（`{tid}`）。{vibe}。版式特征：{note}。

---

## 设计变量

主色 `{p}` | 浅底 `{light}` | 下划线 `{under}` | 深字 `{accent}`

---

## 开篇 — 线框摘要

```html
<section style="margin:0 0 32px;padding:0 0 20px;border-bottom:1px solid {under};">
  <p style="margin:0 0 8px;font-size:10px;letter-spacing:4px;color:{p};font-weight:600;"><span leaf="">ABSTRACT</span></p>
  <p style="margin:0;font-size:15px;color:#3F3F46;line-height:1.9;"><span leaf="">{{{{导语}}}}</span></p>
</section>
```

## 章节 — 线号标题

```html
<section style="margin:36px 0 18px;">
  <p style="margin:0 0 6px;font-size:11px;color:{p};letter-spacing:3px;font-weight:600;"><span leaf="">{{{{编号}}}} — {{{{中文小标签}}}}</span></p>
  <p style="margin:0;font-size:19px;font-weight:700;color:{accent};line-height:1.4;letter-spacing:-0.3px;"><span leaf="">{{{{章节标题}}}}</span></p>
  <section style="margin-top:14px;width:48px;height:1px;background:{p};font-size:0;line-height:0;overflow:hidden;"><span leaf=""><br></span></section>
</section>
```

## 正文

```html
<p style="margin:0 0 18px;font-size:15px;color:#52525B;line-height:1.95;"><span leaf="">段落。</span></p>
```

## 数据/要点（线框）

```html
<section style="margin:0 0 16px;padding:14px 16px;border:1px solid {under};background:{light};">
  <p style="margin:0;font-size:14px;color:{accent};line-height:1.8;"><span leaf="">{{{{要点}}}}</span></p>
</section>
```

## 引用

```html
<p style="margin:0 0 18px;font-size:14px;color:#71717A;line-height:1.85;font-style:normal;"><span leaf=""><span style="color:{p};font-weight:700;"><span leaf="">— </span></span>引用句</span></p>
```
{_shared_footer(p, under)}
"""


def render_kongshan(t: tuple) -> str:
    tid, name, p, light, under, accent, vibe, note = t
    return f"""# 公众号排版组件库 —— {name}

> **伽观 CMS 原创主题**（`{tid}`）。{vibe}。版式特征：{note}。

---

## 设计变量

主色 `{p}` | 浅底 `{light}` | 下划线 `{under}` | 深字 `{accent}`

---

## 开篇 — 居中摘录

```html
<section style="margin:0 0 36px;padding:28px 20px;text-align:center;background:{light};border-radius:4px;">
  <p style="margin:0;font-size:16px;color:{accent};line-height:2;font-weight:500;"><span leaf="">{{{{开篇摘录}}}}</span></p>
</section>
```

## 章节 — 细线编号

```html
<section style="margin:40px 0 20px;text-align:center;">
  <p style="margin:0 0 8px;font-size:12px;color:{p};letter-spacing:6px;font-weight:500;"><span leaf="">{{{{编号}}}}</span></p>
  <p style="margin:0;font-size:17px;font-weight:600;color:{accent};line-height:1.6;"><span leaf="">{{{{章节标题}}}}</span></p>
  <section style="margin:16px auto 0;width:40px;height:1px;background:{under};font-size:0;line-height:0;overflow:hidden;"><span leaf=""><br></span></section>
</section>
```

## 正文

```html
<p style="margin:0 0 20px;font-size:15px;color:#44403C;line-height:2;"><span leaf="">段落。</span></p>
```

## 居中金句

```html
<section style="margin:24px 0;padding:20px 16px;text-align:center;border-top:1px solid {under};border-bottom:1px solid {under};">
  <p style="margin:0;font-size:15px;color:{accent};line-height:1.9;"><span leaf="">慢读金句</span></p>
</section>
```

## 引用

```html
<p style="margin:0 0 20px;padding:0 24px;font-size:14px;color:#78716C;line-height:1.95;text-align:center;"><span leaf="">轻引用</span></p>
```
{_shared_footer(p, under)}
"""


def render_piaotie(t: tuple) -> str:
    tid, name, p, light, under, accent, vibe, note = t
    return f"""# 公众号排版组件库 —— {name}

> **伽观 CMS 原创主题**（`{tid}`）。{vibe}。版式特征：{note}。

---

## 设计变量

主色 `{p}` | 浅底 `{light}` | 下划线 `{under}` | 深字 `{accent}`

---

## 开篇 — 票根头

```html
<section style="margin:0 0 24px;padding:18px 20px;background:{light};border:2px dashed {p};border-radius:6px;">
  <p style="margin:0 0 6px;font-size:11px;color:{p};font-weight:800;letter-spacing:2px;"><span leaf="">TICKET · 入场</span></p>
  <p style="margin:0;font-size:15px;color:#065F46;line-height:1.75;"><span leaf="">{{{{导语}}}}</span></p>
</section>
```

## 章节 — 虚线票券

```html
<section style="margin:28px 0 14px;padding:16px 18px;border:1.5px dashed {under};border-radius:8px;background:#fff;">
  <section style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
    <span style="font-size:11px;font-weight:800;color:{p};letter-spacing:1px;"><span leaf="">NO.{{{{编号}}}}</span></span>
    <span style="font-size:10px;color:{accent};padding:2px 8px;border:1px solid {p};border-radius:4px;"><span leaf="">{{{{中文小标签}}}}</span></span>
  </section>
  <p style="margin:0;font-size:17px;font-weight:700;color:#111827;line-height:1.4;"><span leaf="">{{{{章节标题}}}}</span></p>
</section>
```

## 正文

```html
<p style="margin:0 0 14px;font-size:15px;color:#374151;line-height:1.8;"><span leaf="">段落。</span></p>
```

## 对比/结论条

```html
<section style="margin:0 0 14px;padding:12px 14px;background:{light};border-left:4px double {p};">
  <p style="margin:0;font-size:14px;color:{accent};font-weight:600;line-height:1.75;"><span leaf="">{{{{结论或对比要点}}}}</span></p>
</section>
```

## 引用

```html
<section style="margin:0 0 14px;padding:10px 12px;border:1px dotted {under};">
  <p style="margin:0;font-size:13px;color:#047857;line-height:1.7;"><span leaf="">备注引用</span></p>
</section>
```
{_shared_footer(p, under)}
"""


def render_mocheng(t: tuple) -> str:
    tid, name, p, light, under, accent, vibe, note = t
    return f"""# 公众号排版组件库 —— {name}

> **伽观 CMS 原创主题**（`{tid}`）。{vibe}。版式特征：{note}。

---

## 设计变量

主色 `{p}` | 浅底 `{light}` | 下划线 `{under}` | 深字 `{accent}`

---

## 开篇 — 编者按

```html
<section style="margin:0 0 28px;padding:16px 18px;background:{p};border-radius:6px;">
  <p style="margin:0 0 6px;font-size:11px;color:{accent};font-weight:700;letter-spacing:2px;"><span leaf="">EDITOR'S NOTE</span></p>
  <p style="margin:0;font-size:14px;color:#E5E7EB;line-height:1.8;"><span leaf="">{{{{编者按/导语}}}}</span></p>
</section>
```

## 章节 — 墨橙章头

```html
<section style="margin:32px 0 16px;">
  <section style="padding:10px 14px;background:{p};border-radius:4px 4px 0 0;">
    <p style="margin:0;font-size:11px;color:{accent};font-weight:700;letter-spacing:1px;"><span leaf="">{{{{编号}}}} · {{{{中文小标签}}}}</span></p>
  </section>
  <section style="padding:14px 16px;background:{light};border:1px solid {under};border-top:none;border-radius:0 0 6px 6px;">
    <p style="margin:0;font-size:18px;font-weight:800;color:#1C1917;line-height:1.4;"><span leaf="">{{{{章节标题}}}}</span></p>
  </section>
</section>
```

## 正文

```html
<p style="margin:0 0 16px;font-size:15px;color:#44403C;line-height:1.85;"><span leaf="">段落。</span></p>
```

## 案例摘要框

```html
<section style="margin:0 0 14px;padding:14px 16px;background:#fff;border-bottom:3px solid {accent};">
  <p style="margin:0 0 4px;font-size:12px;font-weight:700;color:{accent};"><span leaf="">{{{{节点标签}}}}</span></p>
  <p style="margin:0;font-size:14px;color:#374151;line-height:1.75;"><span leaf="">{{{{节点正文}}}}</span></p>
</section>
```

## 引用

```html
<section style="margin:0 0 16px;padding:12px 14px;border-left:4px solid {accent};background:{light};">
  <p style="margin:0;font-size:14px;color:#57534E;line-height:1.8;"><span leaf="">人物引语</span></p>
</section>
```
{_shared_footer(p, under)}
"""


RENDERERS = {
    "qingjian": render_qingjian,
    "chilun": render_chilun,
    "suyan": render_suyan,
    "kongshan": render_kongshan,
    "piaotie": render_piaotie,
    "mocheng": render_mocheng,
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    name_by_id = {t[0]: t[1] for t in THEMES}
    under_by_id = {t[0]: t[4] for t in THEMES}

    for theme in THEMES:
        tid = theme[0]
        path = OUT / f"theme-{tid}.md"
        path.write_text(RENDERERS[tid](theme), encoding="utf-8")
        print("wrote", path.relative_to(ROOT))

    rows = []
    for genre, tid in GENRE_MAP:
        cn = name_by_id[tid]
        under = under_by_id[tid]
        rows.append(
            f"| {genre} | {tid} | {cn} | "
            f"`references/cms-themes/theme-{tid}.md` | "
            f"`border-bottom:2px solid {under};font-weight:600;` |"
        )

    theme_table = []
    for t in THEMES:
        tid, cn, p, _l, under, _a, vibe, _n = t
        theme_table.append(
            f"| {cn} | `{p}` | {vibe} | "
            f"`references/cms-themes/theme-{tid}.md` | "
            f"`border-bottom:2px solid {under};font-weight:600;` |"
        )

    index = f"""# 伽观 CMS 主题索引（6 套原创）

CMS 排版**默认读本表**：自动模式先判定 `genre`，再映射到下列 6 套之一；手动可选具体主题 id。

每个主题英文 id = 文件名 `theme-{{id}}.md` 中的 `{{id}}`。

## 六套主题

| 主题 | 主色 | 气质 | 组件库 | 正文下划线 CSS |
|------|------|------|--------|---------------|
{chr(10).join(theme_table)}

## 体裁 → 主题（自动）

| genre | theme | 主题名 | 组件库 | 正文下划线 CSS |
|-------|-------|--------|--------|---------------|
{chr(10).join(rows)}

## 规则

- 自动：`theme` 回传上表 `theme` 列（如 `qingjian`）。
- 手动：用户指定主题 id 时直接用对应行组件库。
- 代码块/图片：`references/common-components.md`，主色换当前主题主色。
- 同一篇只用一套主题。
"""
    (OUT / "theme-index.md").write_text(index, encoding="utf-8")
    print("wrote", (OUT / "theme-index.md").relative_to(ROOT))


if __name__ == "__main__":
    main()
