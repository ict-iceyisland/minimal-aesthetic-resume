#!/usr/bin/env python3
"""
极简双栏 CV 生成器
用法: python3 generate_cv.py content.json [output.pdf]

content.json 格式见 cv_content_sample.json
"""

import json
import sys
import html as html_mod
from weasyprint import HTML


def hl(text):
    """将【】包裹的文字转为加粗高亮 span"""
    import re
    return re.sub(r'【(.+?)】', r'<span class="hl">\1</span>', text)


def build_tags(tags):
    if not tags:
        return ""
    items = ''.join(f'<span class="tag">{html_mod.escape(t)}</span>' for t in tags)
    return f'<div class="tag-row">{items}</div>'


def build_summary_list(items):
    if not items:
        return ""
    lis = ''.join(f'<li>{hl(html_mod.escape(item))}</li>' for item in items)
    return f'<ul class="summary-list" style="margin-top:3pt;">{lis}</ul>'


def build_edu(edu_list):
    blocks = []
    for edu in edu_list:
        date_city = edu.get("date", "")
        if edu.get("city"):
            date_city += f' ｜ {edu["city"]}'
        detail = html_mod.escape(edu.get("detail", ""))
        blocks.append(f'''
      <div class="edu-header">
        <div class="edu-school">{html_mod.escape(edu["school"])}</div>
        <div class="edu-date">{html_mod.escape(date_city)}</div>
      </div>
      <div class="edu-detail">{detail}</div>''')
    return '\n'.join(blocks)


def build_exp_items(items):
    """构建一级列表"""
    lis = ''.join(f'<li>{hl(html_mod.escape(item))}</li>' for item in items)
    return f'<ul class="exp-items">{lis}</ul>'


def build_exp_sub(items):
    """构建二级子列表"""
    lis = ''.join(f'<li>{hl(html_mod.escape(item))}</li>' for item in items)
    return f'<ul class="exp-sub">{lis}</ul>'


def build_exp_blocks(blocks):
    result = []
    for block in blocks:
        title = html_mod.escape(block["title"])
        items_html = build_exp_items(block.get("items", []))
        sub_html = build_exp_sub(block.get("sub_items", [])) if block.get("sub_items") else ""
        result.append(f'''
        <div class="exp-block">
          <div class="exp-block-title">{title}</div>
          {items_html}
          {sub_html}
        </div>''')
    return '\n'.join(result)


def build_experience(exp_list):
    entries = []
    for exp in exp_list:
        company = html_mod.escape(exp["company"])
        date = html_mod.escape(exp.get("date", ""))
        role = html_mod.escape(exp.get("role", ""))
        blocks_html = build_exp_blocks(exp.get("blocks", []))
        entries.append(f'''
      <div class="exp-entry">
        <div class="exp-header">
          <div class="exp-company">{company}</div>
          <div class="exp-date">{date}</div>
        </div>
        <div class="exp-role">{role}</div>
        {blocks_html}
      </div>''')
    return '\n'.join(entries)


def build_other(other_items):
    result = []
    for item in other_items:
        label = html_mod.escape(item["label"])
        if item.get("link"):
            value = f'<a class="patent-link" href="{html_mod.escape(item["link"])}">{html_mod.escape(item["value"])}</a>'
        else:
            value = html_mod.escape(item["value"])
        result.append(f'<div class="other-item"><span class="other-label">{label}：</span>{value}</div>')
    return '\n      '.join(result)


def generate_cv(data):
    name = html_mod.escape(data["name"])
    phone = html_mod.escape(data["phone"])
    email = html_mod.escape(data["email"])
    linkedin_url = html_mod.escape(data.get("linkedin_url", ""))
    linkedin_text = html_mod.escape(data.get("linkedin_text", ""))

    summary = data.get("summary", {})
    summary_headline = hl(html_mod.escape(summary.get("headline", "")))
    tags_html = build_tags(summary.get("tags", []))
    summary_list_html = build_summary_list(summary.get("points", []))

    edu_html = build_edu(data.get("education", []))
    exp_html = build_experience(data.get("experience", []))
    other_html = build_other(data.get("other", []))

    # 联系方式：如果没有 LinkedIn 则不显示该行
    contact_lines = [
        f'<div class="contact-item"><span class="contact-label">Tel</span><span>{phone}</span></div>',
        f'<div class="contact-item"><span class="contact-label">Mail</span><span>{email}</span></div>',
    ]
    if linkedin_url:
        contact_lines.append(
            f'<div class="contact-item"><span class="contact-label">In</span><a href="{linkedin_url}">{linkedin_text}</a></div>'
        )
    contacts_html = '\n    '.join(contact_lines)

    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{name} - 简历</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;600;700;900&family=Roboto:wght@400;500;700&display=swap');

  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  @page {{ size: A4; margin: 0; }}

  body {{
    font-family: 'Noto Sans SC', 'PingFang SC', 'Source Han Sans SC', sans-serif;
    background: #fff;
    color: #333;
    -webkit-font-smoothing: antialiased;
  }}

  .page {{
    width: 210mm;
    height: 297mm;
    margin: 0 auto;
    display: flex;
    overflow: hidden;
  }}

  .sidebar {{
    width: 56mm;
    background: #F7F8F9;
    padding: 13mm 5.5mm 10mm 6mm;
    flex-shrink: 0;
  }}

  .sidebar .name {{
    font-size: 22pt;
    font-weight: 900;
    color: #000;
    letter-spacing: 0.6pt;
    line-height: 1.25;
    margin-bottom: 12pt;
  }}

  .contact-item {{
    display: flex;
    align-items: flex-start;
    gap: 4pt;
    margin-bottom: 5pt;
    font-size: 6.8pt;
    color: #333;
    line-height: 1.5;
  }}
  .contact-label {{
    font-size: 6pt;
    color: #7F8C8D;
    font-weight: 500;
    min-width: 14pt;
    flex-shrink: 0;
  }}
  .contact-item a {{ color: #333; text-decoration: none; }}

  .main {{
    flex: 1;
    background: #fff;
    padding: 13mm 7mm 10mm 7mm;
  }}

  .section {{ margin-bottom: 8pt; }}
  .section:last-child {{ margin-bottom: 0; }}
  .section-title {{
    font-size: 11pt;
    font-weight: 700;
    color: #000;
    padding-bottom: 2.5pt;
    border-bottom: 1.2pt solid #000;
    margin-bottom: 5pt;
  }}

  .summary-hl {{
    font-size: 8pt;
    font-weight: 700;
    color: #000;
    margin-bottom: 3pt;
    line-height: 1.6;
  }}
  .summary-list {{ list-style: none; }}
  .summary-list li {{
    font-size: 7.5pt;
    color: #333;
    padding-left: 9pt;
    position: relative;
    margin-bottom: 1.5pt;
    line-height: 1.6;
  }}
  .summary-list li::before {{
    content: '·';
    position: absolute;
    left: 2pt; top: 0;
    color: #555;
    font-weight: 700;
  }}
  .tag-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 3pt;
    margin-top: 2pt;
  }}
  .tag {{
    display: inline-block;
    font-size: 6pt;
    color: #000;
    background: #EBEDEF;
    border-radius: 2pt;
    padding: 1pt 3.5pt;
    line-height: 1.4;
    white-space: nowrap;
  }}

  .edu-header {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 1pt;
  }}
  .edu-school {{
    font-size: 8.2pt;
    font-weight: 700;
    color: #000;
  }}
  .edu-date {{
    font-family: 'Roboto', 'Helvetica', sans-serif;
    font-size: 7pt;
    color: #7F8C8D;
    white-space: nowrap;
  }}
  .edu-detail {{
    font-size: 7.5pt;
    color: #333;
    line-height: 1.5;
  }}

  .exp-entry {{
    padding-bottom: 6pt;
    margin-bottom: 6pt;
    border-bottom: 0.5pt solid #E0E0E0;
  }}
  .exp-entry:last-child {{
    border-bottom: none;
    margin-bottom: 0;
    padding-bottom: 0;
  }}
  .exp-header {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 0.5pt;
  }}
  .exp-company {{
    font-size: 8.2pt;
    font-weight: 700;
    color: #000;
  }}
  .exp-date {{
    font-family: 'Roboto', 'Helvetica', sans-serif;
    font-size: 7pt;
    color: #7F8C8D;
    white-space: nowrap;
  }}
  .exp-role {{
    font-size: 7.2pt;
    color: #666;
    margin-bottom: 3pt;
  }}

  .exp-block {{ margin-bottom: 4pt; }}
  .exp-block:last-child {{ margin-bottom: 0; }}
  .exp-block-title {{
    font-size: 7.5pt;
    font-weight: 700;
    color: #000;
    margin-bottom: 1.5pt;
  }}

  .exp-items {{ list-style: none; }}
  .exp-items li {{
    font-size: 7pt;
    color: #333;
    padding-left: 9pt;
    position: relative;
    margin-bottom: 2.5pt;
    line-height: 1.6;
  }}
  .exp-items li::before {{
    content: '·';
    position: absolute;
    left: 2pt; top: 0;
    color: #555;
    font-weight: 700;
    font-size: 8pt;
  }}

  .exp-sub {{ list-style: none; margin-top: 1pt; }}
  .exp-sub li {{
    font-size: 7pt;
    color: #333;
    padding-left: 17pt;
    position: relative;
    margin-bottom: 2pt;
    line-height: 1.6;
  }}
  .exp-sub li::before {{
    content: '·';
    position: absolute;
    left: 10pt; top: 0;
    color: #555;
    font-weight: 700;
    font-size: 8pt;
  }}

  .hl {{ font-weight: 700; color: #000; }}

  .other-item {{
    font-size: 7pt;
    color: #333;
    padding-left: 9pt;
    position: relative;
    margin-bottom: 2pt;
    line-height: 1.6;
  }}
  .other-item::before {{
    content: '·';
    position: absolute;
    left: 2pt; top: 0;
    color: #555;
    font-weight: 700;
    font-size: 8pt;
  }}
  .other-label {{
    font-weight: 700;
    color: #000;
  }}
  .patent-link {{
    color: #555;
    text-decoration: underline;
    text-underline-offset: 2px;
  }}
</style>
</head>
<body>
<div class="page">

  <div class="sidebar">
    <div class="name">{name}</div>
    {contacts_html}
  </div>

  <div class="main">

    <div class="section">
      <div class="section-title">个人总结</div>
      <div class="summary-hl">{summary_headline}</div>
      {tags_html}
      {summary_list_html}
    </div>

    <div class="section">
      <div class="section-title">教育经历</div>
      {edu_html}
    </div>

    <div class="section">
      <div class="section-title">工作经历</div>
      {exp_html}
    </div>

    <div class="section">
      <div class="section-title">其他</div>
      {other_html}
    </div>
  </div>

</div>
</body>
</html>'''


def main():
    if len(sys.argv) < 2:
        print("用法: python3 generate_cv.py content.json [output.pdf]")
        sys.exit(1)

    json_path = sys.argv[1]
    output_pdf = sys.argv[2] if len(sys.argv) > 2 else "output_cv.pdf"

    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    html_content = generate_cv(data)

    # 同时保存 HTML 方便调试
    html_output = output_pdf.replace('.pdf', '.html')
    with open(html_output, 'w', encoding='utf-8') as f:
        f.write(html_content)

    HTML(string=html_content).write_pdf(output_pdf)
    print(f"✅ PDF 已生成: {output_pdf}")
    print(f"✅ HTML 已保存: {html_output}")


if __name__ == '__main__':
    main()
