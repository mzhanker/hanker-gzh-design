# 公众号排版组件库 —— 票贴

> **伽观 CMS 原创主题**（`piaotie`）。对比、测评与票据感。版式特征：虚线票根框 + 角标印章条。

---

## 设计变量

主色 `#059669` | 浅底 `#ECFDF5` | 下划线 `#A7F3D0` | 深字 `#047857`

---

## 开篇 — 票根头

```html
<section style="margin:0 0 24px;padding:18px 20px;background:#ECFDF5;border:2px dashed #059669;border-radius:6px;">
  <p style="margin:0 0 6px;font-size:11px;color:#059669;font-weight:800;letter-spacing:2px;"><span leaf="">TICKET · 入场</span></p>
  <p style="margin:0;font-size:15px;color:#065F46;line-height:1.75;"><span leaf="">{{导语}}</span></p>
</section>
```

## 章节 — 虚线票券

```html
<section style="margin:28px 0 14px;padding:16px 18px;border:1.5px dashed #A7F3D0;border-radius:8px;background:#fff;">
  <section style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
    <span style="font-size:11px;font-weight:800;color:#059669;letter-spacing:1px;"><span leaf="">NO.{{编号}}</span></span>
    <span style="font-size:10px;color:#047857;padding:2px 8px;border:1px solid #059669;border-radius:4px;"><span leaf="">{{中文小标签}}</span></span>
  </section>
  <p style="margin:0;font-size:17px;font-weight:700;color:#111827;line-height:1.4;"><span leaf="">{{章节标题}}</span></p>
</section>
```

## 正文

```html
<p style="margin:0 0 14px;font-size:15px;color:#374151;line-height:1.8;"><span leaf="">段落。</span></p>
```

## 对比/结论条

```html
<section style="margin:0 0 14px;padding:12px 14px;background:#ECFDF5;border-left:4px double #059669;">
  <p style="margin:0;font-size:14px;color:#047857;font-weight:600;line-height:1.75;"><span leaf="">{{结论或对比要点}}</span></p>
</section>
```

## 引用

```html
<section style="margin:0 0 14px;padding:10px 12px;border:1px dotted #A7F3D0;">
  <p style="margin:0;font-size:13px;color:#047857;line-height:1.7;"><span leaf="">备注引用</span></p>
</section>
```

## 组件 — 签名区

```html
<section style="margin:36px 0 8px;padding-top:18px;border-top:1px solid #A7F3D0;">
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

正文下划线 CSS（权威）：`border-bottom:2px solid #A7F3D0;font-weight:600;`

