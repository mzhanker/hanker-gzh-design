# 公众号排版组件库 —— 墨橙札

> **伽观 CMS 原创主题**（`mocheng`）。案例、访谈与内刊。版式特征：墨黑章头带 + 橙线摘要框。

---

## 设计变量

主色 `#1E1F23` | 浅底 `#FFF7ED` | 下划线 `#FDBA74` | 深字 `#ED7B2F`

---

## 开篇 — 编者按

```html
<section style="margin:0 0 28px;padding:16px 18px;background:#1E1F23;border-radius:6px;">
  <p style="margin:0 0 6px;font-size:11px;color:#ED7B2F;font-weight:700;letter-spacing:2px;"><span leaf="">EDITOR'S NOTE</span></p>
  <p style="margin:0;font-size:14px;color:#E5E7EB;line-height:1.8;"><span leaf="">{{编者按/导语}}</span></p>
</section>
```

## 章节 — 墨橙章头

```html
<section style="margin:32px 0 16px;">
  <section style="padding:10px 14px;background:#1E1F23;border-radius:4px 4px 0 0;">
    <p style="margin:0;font-size:11px;color:#ED7B2F;font-weight:700;letter-spacing:1px;"><span leaf="">{{编号}} · {{中文小标签}}</span></p>
  </section>
  <section style="padding:14px 16px;background:#FFF7ED;border:1px solid #FDBA74;border-top:none;border-radius:0 0 6px 6px;">
    <p style="margin:0;font-size:18px;font-weight:800;color:#1C1917;line-height:1.4;"><span leaf="">{{章节标题}}</span></p>
  </section>
</section>
```

## 正文

```html
<p style="margin:0 0 16px;font-size:15px;color:#44403C;line-height:1.85;"><span leaf="">段落。</span></p>
```

## 案例摘要框

```html
<section style="margin:0 0 14px;padding:14px 16px;background:#fff;border-bottom:3px solid #ED7B2F;">
  <p style="margin:0 0 4px;font-size:12px;font-weight:700;color:#ED7B2F;"><span leaf="">{{节点标签}}</span></p>
  <p style="margin:0;font-size:14px;color:#374151;line-height:1.75;"><span leaf="">{{节点正文}}</span></p>
</section>
```

## 引用

```html
<section style="margin:0 0 16px;padding:12px 14px;border-left:4px solid #ED7B2F;background:#FFF7ED;">
  <p style="margin:0;font-size:14px;color:#57534E;line-height:1.8;"><span leaf="">人物引语</span></p>
</section>
```

## 组件 — 签名区

```html
<section style="margin:36px 0 8px;padding-top:18px;border-top:1px solid #FDBA74;">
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

正文下划线 CSS（权威）：`border-bottom:2px solid #FDBA74;font-weight:600;`

