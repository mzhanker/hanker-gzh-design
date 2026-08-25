# 公众号排版组件库 —— 素砚

> **伽观 CMS 原创主题**（`suyan`）。专业、科技与极简。版式特征：纯线框分区 + 小号全大写标签。

---

## 设计变量

主色 `#52525B` | 浅底 `#F4F4F5` | 下划线 `#A1A1AA` | 深字 `#27272A`

---

## 开篇 — 线框摘要

```html
<section style="margin:0 0 32px;padding:0 0 20px;border-bottom:1px solid #A1A1AA;">
  <p style="margin:0 0 8px;font-size:10px;letter-spacing:4px;color:#52525B;font-weight:600;"><span leaf="">ABSTRACT</span></p>
  <p style="margin:0;font-size:15px;color:#3F3F46;line-height:1.9;"><span leaf="">{{导语}}</span></p>
</section>
```

## 章节 — 线号标题

```html
<section style="margin:36px 0 18px;">
  <p style="margin:0 0 6px;font-size:11px;color:#52525B;letter-spacing:3px;font-weight:600;"><span leaf="">{{编号}} — {{中文小标签}}</span></p>
  <p style="margin:0;font-size:19px;font-weight:700;color:#27272A;line-height:1.4;letter-spacing:-0.3px;"><span leaf="">{{章节标题}}</span></p>
  <section style="margin-top:14px;width:48px;height:1px;background:#52525B;font-size:0;line-height:0;overflow:hidden;"><span leaf=""><br></span></section>
</section>
```

## 正文

```html
<p style="margin:0 0 18px;font-size:15px;color:#52525B;line-height:1.95;"><span leaf="">段落。</span></p>
```

## 数据/要点（线框）

```html
<section style="margin:0 0 16px;padding:14px 16px;border:1px solid #A1A1AA;background:#F4F4F5;">
  <p style="margin:0;font-size:14px;color:#27272A;line-height:1.8;"><span leaf="">{{要点}}</span></p>
</section>
```

## 引用

```html
<p style="margin:0 0 18px;font-size:14px;color:#71717A;line-height:1.85;font-style:normal;"><span leaf=""><span style="color:#52525B;font-weight:700;"><span leaf="">— </span></span>引用句</span></p>
```

## 组件 — 签名区

```html
<section style="margin:36px 0 8px;padding-top:18px;border-top:1px solid #A1A1AA;">
  <p style="margin:0 0 8px;font-size:14px;color:#4B5563;line-height:1.75;"><span leaf="">{{简介}}</span></p>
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

正文下划线 CSS（权威）：`border-bottom:2px solid #A1A1AA;font-weight:600;`

