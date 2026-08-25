# 公众号排版组件库 —— 空山

> **伽观 CMS 原创主题**（`kongshan`）。随笔、书评与慢读。版式特征：大留白 + 居中摘录 + 细线分隔。

---

## 设计变量

主色 `#4A5D52` | 浅底 `#F0F4F2` | 下划线 `#B5C8BC` | 深字 `#2F3D36`

---

## 开篇 — 居中摘录

```html
<section style="margin:0 0 36px;padding:28px 20px;text-align:center;background:#F0F4F2;border-radius:4px;">
  <p style="margin:0;font-size:16px;color:#2F3D36;line-height:2;font-weight:500;"><span leaf="">{{开篇摘录}}</span></p>
</section>
```

## 章节 — 细线编号

```html
<section style="margin:40px 0 20px;text-align:center;">
  <p style="margin:0 0 8px;font-size:12px;color:#4A5D52;letter-spacing:6px;font-weight:500;"><span leaf="">{{编号}}</span></p>
  <p style="margin:0;font-size:17px;font-weight:600;color:#2F3D36;line-height:1.6;"><span leaf="">{{章节标题}}</span></p>
  <section style="margin:16px auto 0;width:40px;height:1px;background:#B5C8BC;font-size:0;line-height:0;overflow:hidden;"><span leaf=""><br></span></section>
</section>
```

## 正文

```html
<p style="margin:0 0 20px;font-size:15px;color:#44403C;line-height:2;"><span leaf="">段落。</span></p>
```

## 居中金句

```html
<section style="margin:24px 0;padding:20px 16px;text-align:center;border-top:1px solid #B5C8BC;border-bottom:1px solid #B5C8BC;">
  <p style="margin:0;font-size:15px;color:#2F3D36;line-height:1.9;"><span leaf="">慢读金句</span></p>
</section>
```

## 引用

```html
<p style="margin:0 0 20px;padding:0 24px;font-size:14px;color:#78716C;line-height:1.95;text-align:center;"><span leaf="">轻引用</span></p>
```

## 组件 — 签名区

```html
<section style="margin:36px 0 8px;padding-top:18px;border-top:1px solid #B5C8BC;">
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

正文下划线 CSS（权威）：`border-bottom:2px solid #B5C8BC;font-weight:600;`

