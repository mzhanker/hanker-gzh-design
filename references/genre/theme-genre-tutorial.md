# 公众号排版组件库 —— 体裁·教程

> **体裁专属视觉主题**（CMS）：对应体裁「教程」。薄组件库——只含本篇必需结构，代码块/图片用 `references/common-components.md`（主色换成 `#0F766E`）。
>
> **气质**：步骤清晰、信息密度中高。核心组合：step-label + 代码块 + 提示条。
>
> **平台红线**：禁 `<style>/<script>/class/id/div/position/float/@media/grid`；样式全内联；文字节点 `<span leaf="">` 包裹。

---

## 设计变量速查表

```
主色：     #0F766E
浅底：     #CCFBF1
下划线：   #5EEAD4
强调深色： #115E59
正文色：   #374151
标题色：   #111827
辅助灰：   #9CA3AF
正文字号： 15px
行高：     1.8
最大宽度： 677px
```

字体栈：`-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif`

正文下划线 CSS（权威）：`border-bottom:2px solid #5EEAD4;font-weight:600;`

---

## 组件 1 全局容器

```html
<section style="max-width:677px;margin:0 auto;background:#ffffff;font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;color:#374151;line-height:1.8;letter-spacing:0.3px;">
  <!-- 组件放这里 -->
</section>
```

---

## 组件 2 体裁头卡 genre-hero

**用途**：开篇气质锚点（非公众号外标题）。可替换 `{{体裁标签}}` / `{{主标题}}` / `{{导语}}`。

```html
<section style="margin:0 0 28px;padding:20px 22px;background:#CCFBF1;border-radius:12px;border-left:4px solid #0F766E;">
  <p style="margin:0 0 8px;font-size:12px;letter-spacing:2px;color:#0F766E;font-weight:700;"><span leaf="">教程</span></p>
  <p style="margin:0 0 10px;font-size:22px;font-weight:800;color:#111827;line-height:1.35;"><span leaf="">{{主标题}}</span></p>
  <p style="margin:0;font-size:14px;color:#4B5563;line-height:1.75;"><span leaf="">{{导语}}</span></p>
</section>
```

无开头引言时可只留体裁标签 + 从首段提炼的短导语；不要编造原文没有的观点。

---

## 组件 3 章节标题 chapter-title

```html
<section style="margin:32px 0 16px;">
  <p style="margin:0 0 6px;font-size:12px;font-weight:700;letter-spacing:1px;color:#0F766E;"><span leaf="">{{中文小标签}} · {{编号}}</span></p>
  <p style="margin:0;font-size:18px;font-weight:800;color:#111827;line-height:1.4;"><span leaf="">{{章节标题}}</span></p>
  <section style="margin-top:10px;height:2px;background:linear-gradient(90deg,#0F766E 0%,#CCFBF1 100%);font-size:0;line-height:0;overflow:hidden;">.</section>
</section>
```

`{{编号}}` 按 `##` 顺序 `01/02/03…`；结语章可用 `终`。

---

## 组件 4 小节标题 subtitle

```html
<p style="margin:20px 0 10px;padding-left:10px;border-left:3px solid #0F766E;font-size:16px;font-weight:700;color:#115E59;"><span leaf="">{{小节标题}}</span></p>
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
<strong style="color:#0F766E;font-weight:700;"><span leaf="">关键词</span></strong>
```

### 6b 下划线标记（默认，每段 1–3 处）

```html
<span style="border-bottom:2px solid #5EEAD4;font-weight:600;"><span leaf="">关键短语</span></span>
```

### 6c 浅底高亮

```html
<span style="background:#CCFBF1;color:#115E59;padding:1px 4px;border-radius:3px;font-weight:600;"><span leaf="">高亮词</span></span>
```

---

## 组件 7 引用 / 金句 quote

```html
<section style="margin:0 0 20px;padding:14px 16px;background:#CCFBF1;border-radius:8px;">
  <p style="margin:0;font-size:15px;color:#115E59;line-height:1.75;font-weight:600;"><span leaf="">「{{金句或引用}}」</span></p>
</section>
```

---

## 组件 8 体裁要点卡 focus-card

**用途**：step-label + 代码块 + 提示条 的主旋律容器（步骤/条目/结论/问答等）。

```html
<section style="margin:0 0 14px;padding:12px 14px;border:1px solid #5EEAD4;border-radius:10px;background:#fff;">
  <p style="margin:0 0 6px;font-size:12px;font-weight:700;color:#0F766E;"><span leaf="">{{要点标签}}</span></p>
  <p style="margin:0;font-size:14px;color:#374151;line-height:1.75;"><span leaf="">{{要点正文}}</span></p>
</section>
```

---

## 组件 9 警示 / 提示 tip（可选）

```html
<section style="margin:0 0 16px;padding:12px 14px;background:#CCFBF1;border-radius:8px;border:1px dashed #0F766E;">
  <p style="margin:0;font-size:13px;color:#115E59;line-height:1.7;"><span leaf="">💡 {{提示内容}}</span></p>
</section>
```

---

## 组件 10 签名区 footer

```html
<section style="margin:36px 0 12px;padding-top:20px;border-top:1px solid #5EEAD4;">
  <p style="margin:0 0 8px;font-size:14px;color:#4B5563;line-height:1.75;"><span leaf="">{{简介}}</span></p>
  <p style="margin:0;font-size:14px;color:#6B7280;line-height:1.75;"><span leaf="">如果你觉得今天这篇有收获，欢迎点赞、在看、转发三连，我们下篇见</span></p>
</section>
```

`{{简介}}` 为完整签名第一句（如「我是老刘，20+年…」）；勿再前缀「我是 {{作者名}}，」。原文已有署名则并入此处，全文仅一处。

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

本主题专供体裁「教程」，配方单一：

| 文章类型 | 核心组件组合 | 点缀组件 |
|---|---|---|
| 教程 | 头卡 2 + 章节 3 + 正文 5 + 要点卡 8 | 引用 7、提示 9、通用库代码/图 |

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
| `` ``` `` / 图片 | 通用库 1a/1b/2a | 主色 `#0F766E` |
| 文末签名 | 10 | 唯一签名区 |
