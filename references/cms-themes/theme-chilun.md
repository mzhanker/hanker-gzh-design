# 公众号排版组件库 —— 赤论

> **伽观 CMS 原创主题**（`chilun`）。观点、快讯与力量感。版式特征：红标编号 + 宽引言带 + 金句横条。

---

## 设计变量

主色 `#DC2626` | 浅底 `#FEF2F2` | 下划线 `#FECACA` | 深字 `#991B1B`

---

## 开篇 — 赤色引言带

```html
<section style="margin:0 0 30px;padding:20px 22px;background:#fff;border-top:4px solid #DC2626;border-bottom:1px solid #FECACA;box-shadow:0 8px 24px -12px rgba(220,38,38,0.15);">
  <p style="margin:0;font-size:16px;color:#1F2937;line-height:1.9;font-weight:600;"><span leaf="">{{金句引言}}</span></p>
</section>
```

## 章节 — 红底方标

```html
<section style="margin:32px 0 16px;">
  <section style="display:flex;align-items:center;margin-bottom:10px;">
    <span style="display:inline-block;padding:4px 10px;background:#DC2626;color:#fff;font-size:12px;font-weight:800;letter-spacing:1px;margin-right:10px;"><span leaf="">{{编号}}</span></span>
    <span style="font-size:11px;color:#991B1B;font-weight:700;letter-spacing:2px;"><span leaf="">{{中文小标签}}</span></span>
  </section>
  <p style="margin:0;font-size:20px;font-weight:800;color:#111827;line-height:1.35;"><span leaf="">{{章节标题}}</span></p>
  <section style="margin-top:12px;height:3px;background:linear-gradient(90deg,#DC2626,#FEF2F2);font-size:0;line-height:0;overflow:hidden;"><span leaf=""><br></span></section>
</section>
```

## 正文

```html
<p style="margin:0 0 16px;font-size:15px;color:#374151;line-height:1.85;"><span leaf="">段落。</span></p>
```

## 金句横条

```html
<section style="margin:20px 0;padding:16px 18px;background:#FEF2F2;border-left:5px solid #DC2626;">
  <p style="margin:0;font-size:15px;color:#991B1B;font-weight:700;line-height:1.8;"><span leaf="">「核心观点句」</span></p>
</section>
```

## 引用

```html
<p style="margin:0 0 16px;padding-left:14px;border-left:2px solid #FECACA;font-size:14px;color:#6B7280;line-height:1.8;"><span leaf="">次要引用</span></p>
```

## 组件 — 签名区

```html
<section style="margin:36px 0 8px;padding-top:18px;border-top:1px solid #FECACA;">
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

正文下划线 CSS（权威）：`border-bottom:2px solid #FECACA;font-weight:600;`

