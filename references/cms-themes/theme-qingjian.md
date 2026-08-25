# 公众号排版组件库 —— 青简

> **伽观 CMS 原创主题**（`qingjian`）。信息流、步骤与清单。版式特征：左竖条章节 + 圆角信息卡叠放。
> 代码块/图片读 `references/common-components.md`（主色 `#0D9488`）。

---

## 设计变量

主色 `#0D9488` | 浅底 `#CCFBF1` | 下划线 `#5EEAD4` | 深字 `#115E59`

---

## 开篇 — 顶栏导读条

```html
<section style="margin:0 0 26px;padding:16px 18px;background:linear-gradient(135deg,#CCFBF1 0%,#ffffff 100%);border-radius:14px;border:1px solid #5EEAD4;">
  <p style="margin:0 0 6px;font-size:11px;letter-spacing:3px;color:#0D9488;font-weight:800;"><span leaf="">READ · 导读</span></p>
  <p style="margin:0;font-size:15px;color:#374151;line-height:1.75;"><span leaf="">{{导语或首段精华}}</span></p>
</section>
```

## 章节 — 左轨圆标

```html
<section style="margin:28px 0 14px;display:flex;align-items:flex-start;">
  <section style="flex-shrink:0;width:36px;height:36px;margin-right:12px;border-radius:50%;background:#0D9488;text-align:center;line-height:36px;">
    <span style="font-size:13px;font-weight:800;color:#fff;"><span leaf="">{{编号}}</span></span>
  </section>
  <section style="flex:1;border-left:3px solid #CCFBF1;padding-left:14px;">
    <p style="margin:0 0 4px;font-size:11px;color:#0D9488;font-weight:700;letter-spacing:1px;"><span leaf="">{{中文小标签}}</span></p>
    <p style="margin:0;font-size:18px;font-weight:800;color:#111827;line-height:1.35;"><span leaf="">{{章节标题}}</span></p>
  </section>
</section>
```

## 正文

```html
<p style="margin:0 0 14px;font-size:15px;color:#374151;line-height:1.85;"><span leaf="">段落文字。</span></p>
```

## 要点卡（清单/步骤）

```html
<section style="margin:0 0 12px;padding:12px 14px;background:#fff;border:1px solid #5EEAD4;border-radius:10px;box-shadow:0 2px 8px rgba(0,0,0,0.04);">
  <p style="margin:0 0 4px;font-size:12px;font-weight:700;color:#0D9488;"><span leaf="">{{要点标签}}</span></p>
  <p style="margin:0;font-size:14px;color:#374151;line-height:1.75;"><span leaf="">{{要点正文}}</span></p>
</section>
```

## 引用

```html
<section style="margin:0 0 16px;padding:12px 14px;background:#CCFBF1;border-radius:8px;border-left:4px solid #0D9488;">
  <p style="margin:0;font-size:14px;color:#115E59;line-height:1.75;"><span leaf="">引用内容</span></p>
</section>
```

## 组件 — 签名区

```html
<section style="margin:36px 0 8px;padding-top:18px;border-top:1px solid #5EEAD4;">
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

正文下划线 CSS（权威）：`border-bottom:2px solid #5EEAD4;font-weight:600;`

