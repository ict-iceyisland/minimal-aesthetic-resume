# Minimal Aesthetic Resume

> A minimalist, well-crafted resume template with a two-column layout, designed for clarity and elegance. One JSON file in, one beautiful PDF out.

[中文文档](#中文文档) | [English](#english)

<p align="center">
  <img src="assets/preview.png" alt="Preview" width="600">
</p>

---

## English

### Features

- **Minimalist Two-Column Layout** — Left sidebar (30%) for identity & contact, right main area (70%) for experience
- **Strict Black-White-Gray Palette** — No distracting colors, pure professional elegance
- **Precise Typography Hierarchy** — 14-level font sizing system from 22pt name to 6pt tags
- **JSON-Driven Generation** — Fill in a structured JSON file, auto-generate PDF with one command
- **Keyword Highlighting** — Wrap key metrics in `【】` to auto-bold them in the output
- **A4 Single Page** — Optimized spacing ensures all content fits perfectly on one page
- **Google Fonts** — Noto Sans SC (Chinese) + Roboto (English/Numbers)

### Quick Start

#### Prerequisites

```bash
pip install weasyprint
```

#### Generate Your Resume

1. Copy and edit the sample content file:

```bash
cp examples/sample_content.json my_resume.json
# Edit my_resume.json with your own content
```

2. Generate PDF:

```bash
python3 generate_cv.py my_resume.json my_resume.pdf
```

This will output both `my_resume.pdf` and `my_resume.html`.

### JSON Content Structure

```json
{
  "name": "Your Name",
  "phone": "+86 138-0000-0000",
  "email": "you@example.com",
  "linkedin_url": "https://www.linkedin.com/in/you/",
  "linkedin_text": "linkedin.com/in/you",

  "summary": {
    "headline": "One-line positioning statement",
    "tags": ["Award 1", "Award 2"],
    "points": ["Core competency 1", "Core competency 2", "Core competency 3"]
  },

  "education": [
    {
      "school": "University Name",
      "date": "2014/09-2018/06",
      "city": "City",
      "detail": "Major, Degree, School (Honors)"
    }
  ],

  "experience": [
    {
      "company": "Company Name",
      "date": "2020/01-2024/12",
      "role": "Job Title ｜ City",
      "blocks": [
        {
          "title": "1. Project Module Title",
          "items": [
            "Description with 【key metrics】 auto-highlighted",
            "Another bullet point"
          ],
          "sub_items": [
            "Optional second-level bullet (indented deeper)"
          ]
        }
      ]
    }
  ],

  "other": [
    { "label": "Languages", "value": "Fluent in English and Chinese" },
    { "label": "Skills", "value": "Product Management, System Design, ..." },
    { "label": "Patents", "value": "View patent list", "link": "https://patents.google.com/" }
  ]
}
```

### Keyword Highlighting

Wrap any text in `【】` (Chinese brackets) in your JSON, and it will be automatically rendered as **bold black** in the output:

```
"在 【6 个月】内完成从概念到MVP"  →  在 **6 个月** 内完成从概念到MVP
```

### Design Specifications

| Element | Font Size | Weight | Color |
|---------|-----------|--------|-------|
| Name | 22pt | 900 | #000 |
| Section Title | 11pt | 700 | #000 |
| Company / School | 8.2pt | 700 | #000 |
| Summary Headline | 8pt | 700 | #000 |
| Summary Points | 7.5pt | 400 | #333 |
| Project Subtitle | 7.5pt | 700 | #000 |
| Body Text | 7pt | 400 | #333 |
| Role Description | 7.2pt | 400 | #666 |
| Date | 7pt | 400 | #7F8C8D |
| Honor Tags | 6pt | 400 | #000 on #EBEDEF |
| Contact Label | 6pt | 500 | #7F8C8D |

**Layout:** Left sidebar `56mm` (#F7F8F9) + Right main area `flex:1` (#FFFFFF)

**Line Height:** 1.6 for body text, 1.25 for name

**Fonts:** Noto Sans SC (Chinese) / Roboto (English & Numbers)

### File Structure

```
minimal-aesthetic-resume/
├── README.md              # This file
├── LICENSE                # MIT License
├── generate_cv.py         # PDF generation script
├── cv_template.html       # HTML template with placeholders
├── DESIGN_SPEC.md         # Detailed design specification (Chinese)
├── assets/
│   └── preview.png        # Preview image
└── examples/
    ├── sample_content.json    # Sample content (desensitized)
    ├── sample_output.pdf      # Generated sample PDF
    └── sample_output.html     # Generated sample HTML
```

### Customization Tips

- **Content too long?** Reduce body font from `7pt` → `6.5pt`, line-height from `1.6` → `1.5`
- **Content too short?** Increase body font to `7.5pt`, line-height to `1.8`, add section spacing
- **Want different fonts?** Edit the `@import url()` in the CSS and update `font-family`
- **No LinkedIn?** Simply remove the `linkedin_url` field from JSON; the row will be omitted

### License

[MIT License](LICENSE) — Free to use, modify, and distribute.

---

## 中文文档

### 特性

- **极简双栏布局** — 左栏（30%）放置身份与联系方式，右栏（70%）放置核心经历
- **纯黑白灰配色** — 无多余色彩干扰，专业且高级
- **精确的字号层级** — 从 22pt 姓名到 6pt 标签，共 14 级字号体系
- **JSON 驱动生成** — 填写结构化 JSON 文件，一条命令自动生成 PDF
- **关键词高亮** — 用 `【】` 包裹关键数据，自动加粗显示
- **A4 单页呈现** — 优化间距确保所有内容完美适配一页
- **Google Fonts** — 思源黑体（中文）+ Roboto（英文/数字）

### 快速开始

#### 环境准备

```bash
pip install weasyprint
```

#### 生成简历

1. 复制并编辑示例内容文件：

```bash
cp examples/sample_content.json my_resume.json
# 用你自己的内容编辑 my_resume.json
```

2. 生成 PDF：

```bash
python3 generate_cv.py my_resume.json my_resume.pdf
```

将同时输出 `my_resume.pdf` 和 `my_resume.html`。

### JSON 内容结构

```json
{
  "name": "你的姓名",
  "phone": "+86 138-0000-0000",
  "email": "you@example.com",
  "linkedin_url": "https://www.linkedin.com/in/you/",
  "linkedin_text": "linkedin.com/in/you",

  "summary": {
    "headline": "一句话定位（含姓名/年限/领域/前团队）",
    "tags": ["荣誉标签1", "荣誉标签2"],
    "points": ["核心能力1", "核心能力2", "核心能力3"]
  },

  "education": [
    {
      "school": "学校名称",
      "date": "2014/09-2018/06",
      "city": "城市",
      "detail": "专业 学位 学院 （荣誉信息）"
    }
  ],

  "experience": [
    {
      "company": "公司名称",
      "date": "2020/01-2024/12",
      "role": "职位名称 ｜ 城市",
      "blocks": [
        {
          "title": "1. 项目模块标题",
          "items": [
            "描述条目，【关键数据】会被自动加粗",
            "另一条描述"
          ],
          "sub_items": [
            "可选的二级子条目（缩进更深）"
          ]
        }
      ]
    }
  ],

  "other": [
    { "label": "语言", "value": "中英文双语流利" },
    { "label": "技能", "value": "产品管理、系统设计、..." },
    { "label": "专利", "value": "查看专利列表", "link": "https://patents.google.com/" }
  ]
}
```

### 关键词高亮

在 JSON 中用 `【】`（中文方括号）包裹任意文字，输出时将自动渲染为**加粗黑色**：

```
"在 【6 个月】内完成从概念到MVP"  →  在 6 个月 内完成从概念到MVP（加粗）
```

### 设计规格

| 元素 | 字号 | 字重 | 颜色 |
|------|------|------|------|
| 姓名 | 22pt | 900 | #000 |
| 板块标题 | 11pt | 700 | #000 |
| 公司名/学校名 | 8.2pt | 700 | #000 |
| 总结首行 | 8pt | 700 | #000 |
| 总结列表项 | 7.5pt | 400 | #333 |
| 项目子标题 | 7.5pt | 700 | #000 |
| 正文描述 | 7pt | 400 | #333 |
| 职位描述 | 7.2pt | 400 | #666 |
| 日期 | 7pt | 400 | #7F8C8D |
| 荣誉标签 | 6pt | 400 | #000 底色 #EBEDEF |
| 联系方式标签 | 6pt | 500 | #7F8C8D |

**布局：** 左栏 `56mm`（#F7F8F9）+ 右栏 `flex:1`（#FFFFFF）

**行高：** 正文 1.6，姓名 1.25

**字体：** Noto Sans SC（中文）/ Roboto（英文与数字）

### 自定义技巧

- **内容太多？** 正文字号从 `7pt` 调至 `6.5pt`，行高从 `1.6` 调至 `1.5`
- **内容太少？** 正文字号放大至 `7.5pt`，行高调至 `1.8`，增加板块间距
- **换字体？** 修改 CSS 中的 `@import url()` 和 `font-family`
- **没有 LinkedIn？** 从 JSON 中删除 `linkedin_url` 字段即可，该行会自动省略

### 许可证

[MIT License](LICENSE) — 可自由使用、修改和分发。

---

**Made with care.** If you find this template helpful, a star would be appreciated.
