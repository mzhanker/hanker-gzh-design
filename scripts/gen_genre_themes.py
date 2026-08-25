# -*- coding: utf-8 -*-
"""Generate 20 thin genre visual themes for CMS format (original, lean).

Run: python scripts/gen_genre_themes.py
Output: references/genre/theme-*.md + updates theme-index section via stdout tip.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "references" / "genre"

# genre_zh, theme_id, theme_zh, primary, light, underline, accent, vibe, recipe_focus
THEMES: list[tuple[str, str, str, str, str, str, str, str, str]] = [
    ("教程", "genre-tutorial", "体裁·教程", "#0F766E", "#CCFBF1", "#5EEAD4", "#115E59", "步骤清晰、信息密度中高", "step-label + 代码块 + 提示条"),
    ("盘点", "genre-listicle", "体裁·盘点", "#2563EB", "#DBEAFE", "#93C5FD", "#1E40AF", "卡片并列、工具/清单感", "编号卡 + 标签胶囊"),
    ("观点", "genre-opinion", "体裁·观点", "#B91C1C", "#FEE2E2", "#FECACA", "#7F1D1D", "编辑风、力量感金句", "金句引用 + 正文强调"),
    ("访谈", "genre-interview", "体裁·访谈", "#4F46E5", "#E0E7FF", "#A5B4FC", "#312E81", "问答节奏、引语突出", "问句条 + 答段 + 金句"),
    ("数据复盘", "genre-data", "体裁·数据复盘", "#0369A1", "#E0F2FE", "#7DD3FC", "#0C4A6E", "数字锚点、表格友好", "数据卡 + 表格强调"),
    ("随笔", "genre-essay", "体裁·随笔", "#57534E", "#F5F5F4", "#D6D3D1", "#292524", "留白、慢阅读", "大段正文 + 轻引用"),
    ("案例", "genre-case", "体裁·案例", "#C2410C", "#FFEDD5", "#FDBA74", "#7C2D12", "过程叙事、节点清晰", "Case 标签 + 时间线感"),
    ("测评", "genre-review", "体裁·测评", "#047857", "#D1FAE5", "#6EE7B7", "#064E3B", "评分/结论前置", "评分条 + 结论卡"),
    ("清单", "genre-checklist", "体裁·清单", "#7C3AED", "#EDE9FE", "#C4B5FD", "#4C1D95", "勾选感、条目紧凑", "清单项 + 优先级标"),
    ("方法论", "genre-method", "体裁·方法论", "#0E7490", "#CFFAFE", "#67E8F9", "#164E63", "框架图示、层次分明", "框架标题 + 要点列表"),
    ("快讯", "genre-flash", "体裁·快讯", "#DC2626", "#FEF2F2", "#FCA5A5", "#991B1B", "短平快、头条感", "快讯头条 + 短段"),
    ("人物故事", "genre-profile", "体裁·人物故事", "#6D28D9", "#F3E8FF", "#D8B4FE", "#4C1D95", "人物卡、叙事留白", "人物头卡 + 引语"),
    ("书评", "genre-book", "体裁·书评", "#A16207", "#FEF9C3", "#FDE047", "#713F12", "书卷气、引用摘录", "书名条 + 摘录块"),
    ("产品发布", "genre-launch", "体裁·产品发布", "#DB2777", "#FCE7F3", "#F9A8D4", "#9D174D", "发布感、功能点阵列", "发布头图条 + 功能点"),
    ("FAQ", "genre-faq", "体裁·FAQ", "#1D4ED8", "#EFF6FF", "#BFDBFE", "#1E3A8A", "问答对、易扫读", "Q 条 + A 段"),
    ("对比评测", "genre-compare", "体裁·对比评测", "#059669", "#ECFDF5", "#A7F3D0", "#065F46", "左右对比、胜负克制", "对比条 + 结论"),
    ("年报", "genre-annual", "体裁·年报", "#1E3A5F", "#E8EEF5", "#94A3B8", "#0F172A", "内刊年报、沉稳", "年度头 + 数据节"),
    ("社论", "genre-editorial", "体裁·社论", "#18181B", "#F4F4F5", "#A1A1AA", "#09090B", "社论立论、严肃克制", "编者按 + 立论段"),
    ("生活方式", "genre-life", "体裁·生活方式", "#0F766E", "#F0FDFA", "#99F6E4", "#134E4A", "生活气息、柔和", "场景引言 + 轻图文"),
    ("踩坑", "genre-pitfall", "体裁·踩坑", "#EA580C", "#FFF7ED", "#FDBA74", "#9A3412", "警示色、避雷清单", "警示条 + 踩坑卡"),
]


def render(theme: tuple[str, str, str, str, str, str, str, str, str]) -> str:
    genre, tid, name, primary, light, under, accent, vibe, focus = theme
    under_css = f"border-bottom:2px solid {under};font-weight:600;"
    return f"""# 公众号排版组件库 —— {name}

> **体裁专属视觉主题**（CMS）：对应体裁「{genre}」。薄组件库——只含本篇必需结构，代码块/图片用 `references/common-components.md`（主色换成 `{primary}`）。
>
> **气质**：{vibe}。核心组合：{focus}。
>
> **平台红线**：禁 `<style>/<script>/class/id/div/position/float/@media/grid`；样式全内联；文字节点 `<span leaf="">` 包裹。

---

## 设计变量速查表

```
主色：     {primary}
浅底：     {light}
下划线：   {under}
强调深色： {accent}
正文色：   #374151
标题色：   #111827
辅助灰：   #9CA3AF
正文字号： 15px
行高：     1.8
最大宽度： 677px
```

字体栈：`-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif`

正文下划线 CSS（权威）：`{under_css}`

---

## 组件 1 全局容器

```html
<section style="max-width:677px;margin:0 auto;background:#ffffff;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;color:#374151;line-height:1.8;letter-spacing:0.3px;">
  <!-- 组件放这里 -->
</section>
```

---

## 组件 2 体裁头卡 genre-hero

**用途**：开篇气质锚点（非公众号外标题）。可替换 `{{{{体裁标签}}}}` / `{{{{主标题}}}}` / `{{{{导语}}}}`。

```html
<section style="margin:0 0 28px;padding:20px 22px;background:{light};border-radius:12px;border-left:4px solid {primary};">
  <p style="margin:0 0 8px;font-size:12px;letter-spacing:2px;color:{primary};font-weight:700;"><span leaf="">{genre}</span></p>
  <p style="margin:0 0 10px;font-size:22px;font-weight:800;color:#111827;line-height:1.35;"><span leaf="">{{{{主标题}}}}</span></p>
  <p style="margin:0;font-size:14px;color:#4B5563;line-height:1.75;"><span leaf="">{{{{导语}}}}</span></p>
</section>
```

无开头引言时可只留体裁标签 + 从首段提炼的短导语；不要编造原文没有的观点。

---

## 组件 3 章节标题 chapter-title

```html
<section style="margin:32px 0 16px;">
  <p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:1px;color:{primary};"><span leaf="">{{{{中文小标签}}}} · {{{{编号}}}}</span></p>
  <p style="margin:0;font-size:18px;font-weight:800;color:#111827;line-height:1.4;"><span leaf="">{{{{章节标题}}}}</span></p>
  <section style="margin-top:10px;height:2px;background:linear-gradient(90deg,{primary} 0%,{light} 100%);font-size:0;line-height:0;overflow:hidden;">.</section>
</section>
```

`{{{{编号}}}}` 按 `##` 顺序 `01/02/03…`；结语章可用 `终`。

---

## 组件 4 小节标题 subtitle

```html
<p style="margin:20px 0 10px;padding-left:10px;border-left:3px solid {primary};font-size:16px;font-weight:700;color:{accent};"><span leaf="">{{{{小节标题}}}}</span></p>
```

---

## 组件 5 正文段落 paragraph

```html
<p style="margin:0 0 16px;font-size:15px;color:#374151;line-height:1.8;"><span leaf="">正文内容，关键词用组件 6 下划线包裹。</span></p>
```

---

## 组件 6 行内强调

### 6a 主色加粗

```html
<strong style="color:{primary};font-weight:700;"><span leaf="">关键词</span></strong>
```

### 6b 下划线标记（默认，每段 1–3 处）

```html
<span style="{under_css}"><span leaf="">关键短语</span></span>
```

### 6c 浅底高亮

```html
<span style="background:{light};color:{accent};padding:1px 4px;border-radius:3px;font-weight:600;"><span leaf="">高亮词</span></span>
```

---

## 组件 7 引用 / 金句 quote

```html
<section style="margin:0 0 20px;padding:14px 16px;background:{light};border-radius:8px;">
  <p style="margin:0;font-size:15px;color:{accent};line-height:1.75;font-weight:600;"><span leaf="">「{{{{金句或引用}}}}」</span></p>
</section>
```

---

## 组件 8 体裁要点卡 focus-card

**用途**：{focus} 的主旋律容器（步骤/条目/结论/问答等）。

```html
<section style="margin:0 0 14px;padding:12px 14px;border:1px solid {under};border-radius:10px;background:#fff;">
  <p style="margin:0 0 6px;font-size:12px;font-weight:700;color:{primary};"><span leaf="">{{{{要点标签}}}}</span></p>
  <p style="margin:0;font-size:14px;color:#374151;line-height:1.75;"><span leaf="">{{{{要点正文}}}}</span></p>
</section>
```

---

## 组件 9 警示 / 提示 tip（可选）

```html
<section style="margin:0 0 16px;padding:12px 14px;background:{light};border-radius:8px;border:1px dashed {primary};">
  <p style="margin:0;font-size:13px;color:{accent};line-height:1.7;"><span leaf="">💡 {{{{提示内容}}}}</span></p>
</section>
```

---

## 组件 10 签名区 footer

```html
<section style="margin:36px 0 12px;padding-top:20px;border-top:1px solid {under};">
  <p style="margin:0 0 8px;font-size:14px;color:#4B5563;line-height:1.75;"><span leaf="">{{{{简介}}}}</span></p>
  <p style="margin:0;font-size:14px;color:#6B7280;line-height:1.75;"><span leaf="">如果你觉得今天这篇有收获，欢迎点赞、在看、转发三连，我们下篇见</span></p>
</section>
```

`{{{{简介}}}}` 为完整签名第一句（如「我是老刘，20+年…」）；勿再前缀「我是 {{{{作者名}}}}，」。原文已有署名则并入此处，全文仅一处。

---

## 完整文章模板骨架

```html
<section style="max-width:677px;margin:0 auto;background:#ffffff;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;color:#374151;line-height:1.8;">
  <!-- 1. 体裁头卡 2 -->
  <!-- 2. 各章：章节标题 3 → 正文 5 / 小节 4 / 引用 7 / 要点卡 8 / 提示 9 / 通用库图片与代码 -->
  <!-- 3. 签名区 10 -->
</section>
```

---

## 文章类型 → 组件组合配方

本主题专供体裁「{genre}」，配方单一：

| 文章类型 | 核心组件组合 | 点缀组件 |
|---|---|---|
| {genre} | 头卡 2 + 章节 3 + 正文 5 + 要点卡 8 | 引用 7、提示 9、通用库代码/图 |

---

## Markdown → 组件映射

| Markdown | 组件 | 说明 |
|---|---|---|
| 开头 `>` 或首段导语 | 2 头卡导语 | 不编造 |
| `##` | 3 章节标题 | 中文小标签 |
| `###` | 4 小节标题 | |
| 段落 | 5 + 6b 下划线 | 每段 1–3 |
| `**加粗**` | 6a | |
| `==高亮==` | 6c | |
| `>` 非开头 | 7 引用 | |
| 步骤/条目/结论块 | 8 要点卡 | 贴体裁主旋律 |
| 注意/提示 | 9 tip | |
| `` ``` `` / 图片 | 通用库 1a/1b/2a | 主色 `{primary}` |
| 文末签名 | 10 | 唯一签名区 |
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows: list[str] = []
    for t in THEMES:
        genre, tid, name, primary, _light, under, _accent, vibe, _focus = t
        path = OUT / f"theme-{tid}.md"
        path.write_text(render(t), encoding="utf-8")
        under_css = f"border-bottom:2px solid {under};font-weight:600;"
        rows.append(
            f"| {name} | `{primary}` | 体裁「{genre}」专属｜{vibe} | "
            f"`references/genre/theme-{tid}.md` | `{under_css}` |"
        )
        print("wrote", path.relative_to(ROOT))

    index_path = ROOT / "references" / "genre" / "theme-index.md"
    index_body = f"""# 体裁视觉主题索引（CMS 优先）

本表为 **体裁 → 专属视觉主题** 的单一来源。判定体裁后 **1:1** 选用对应主题，不要回退到经典六套（除非用户显式指定经典主题名）。

每个主题的英文标识 = 文件名去掉 `theme-` 与 `.md`（如 `genre-tutorial`）。

## 已注册体裁主题

| 主题 | 主色 | 适用场景 | 组件库文件 | 正文下划线 CSS |
|------|------|---------|-----------|---------------|
""" + "\n".join(rows) + """

## 选择规则

- 判定 `genre` 后，选用上表同一行的组件库；`theme` 回传英文标识（`genre-*`）。
- 用户显式指定经典主题（摸鱼绿等）时，改走 `references/theme-index.md` 经典表。
- 同一篇只用一套主题；代码块/图片读 `references/common-components.md`，主色换本主题主色。
"""
    index_path.write_text(index_body, encoding="utf-8")
    print("wrote", index_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
