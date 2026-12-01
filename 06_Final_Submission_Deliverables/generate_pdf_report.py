import os
import re

MD_PATH = os.path.join(os.path.dirname(__file__), "Master_VAPT_Security_Report.md")
HTML_PATH = os.path.join(os.path.dirname(__file__), "Master_VAPT_Security_Report.html")

def md_to_html(md_text):
    # Basic Markdown parser with styling
    html = md_text

    # Code blocks
    def replace_code_blocks(match):
        lang = match.group(1) or ""
        code = match.group(2).replace("<", "&lt;").replace(">", "&gt;")
        return f'<pre class="code-block {lang}"><code>{code}</code></pre>'
    
    html = re.sub(r'```(\w+)?\n(.*?)```', replace_code_blocks, html, flags=re.DOTALL)

    # Tables
    def parse_table(match):
        lines = [l.strip() for l in match.group(0).strip().split('\n') if l.strip()]
        if len(lines) < 2:
            return match.group(0)
        
        headers = [c.strip() for c in lines[0].strip('|').split('|')]
        # line 1 is separator
        rows = []
        for line in lines[2:]:
            cells = [c.strip() for c in line.strip('|').split('|')]
            rows.append(cells)
        
        table_html = '<table class="report-table"><thead><tr>'
        for h in headers:
            table_html += f'<th>{h}</th>'
        table_html += '</tr></thead><tbody>'
        for r in rows:
            table_html += '<tr>'
            for c in r:
                table_html += f'<td>{c}</td>'
            table_html += '</tr>'
        table_html += '</tbody></table>'
        return table_html

    html = re.sub(r'(\|.+?\|\n\|[-:\s|]+?\|\n(?:\|.+?\|\n?)+)', parse_table, html)

    # Headings
    html = re.sub(r'^# (.+)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.+)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    html = re.sub(r'^#### (.+)$', r'<h4>\1</h4>', html, flags=re.MULTILINE)

    # Bold and italics
    html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
    html = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html)
    html = re.sub(r'`(.+?)`', r'<code>\1</code>', html)

    # Paragraphs and line breaks
    paragraphs = html.split('\n\n')
    formatted = []
    for p in paragraphs:
        p = p.strip()
        if p.startswith('<h') or p.startswith('<table') or p.startswith('<pre') or p.startswith('---'):
            formatted.append(p)
        elif p.startswith('* ') or p.startswith('- '):
            items = [f'<li>{line[2:].strip()}</li>' for line in p.split('\n') if line.strip().startswith(('* ', '- '))]
            formatted.append('<ul>' + ''.join(items) + '</ul>')
        elif re.match(r'^\d+\.', p):
            items = []
            for line in p.split('\n'):
                if re.match(r'^\d+\.', line.strip()):
                    clean_text = re.sub(r'^\d+\.\s*', '', line).strip()
                    items.append(f'<li>{clean_text}</li>')
            formatted.append('<ol>' + ''.join(items) + '</ol>')
        elif p:
            formatted.append(f'<p>{p}</p>')
            
    body = '\n'.join(formatted)

    full_page = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Industrial VAPT Report - FinVault Security Assessment</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            color: #24292e;
            line-height: 1.6;
            margin: 0;
            padding: 40px;
            background: #f6f8fa;
        }}
        .container {{
            max-width: 900px;
            margin: auto;
            background: #ffffff;
            padding: 60px;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        }}
        h1 {{
            color: #0d1117;
            border-bottom: 2px solid #0969da;
            padding-bottom: 12px;
            margin-top: 0;
        }}
        h2 {{
            color: #1f2328;
            border-bottom: 1px solid #d0d7de;
            padding-bottom: 8px;
            margin-top: 35px;
        }}
        h3 {{ color: #24292f; margin-top: 25px; }}
        code {{
            background-color: #eff1f3;
            color: #b31d28;
            padding: 2px 6px;
            border-radius: 4px;
            font-family: SFMono-Regular, Consolas, "Liberation Mono", Menlo, monospace;
            font-size: 0.9em;
        }}
        pre.code-block {{
            background: #161b22;
            color: #e6edf3;
            padding: 16px;
            border-radius: 6px;
            overflow-x: auto;
            font-size: 0.88em;
            line-height: 1.45;
        }}
        pre.code-block code {{
            background: transparent;
            color: #e6edf3;
            padding: 0;
        }}
        .report-table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            font-size: 0.9em;
        }}
        .report-table th, .report-table td {{
            border: 1px solid #d0d7de;
            padding: 10px 12px;
            text-align: left;
        }}
        .report-table th {{
            background: #f6f8fa;
            font-weight: 600;
        }}
        .report-table tr:nth-child(even) {{
            background: #fcfcfc;
        }}
        ul, ol {{ padding-left: 25px; }}
        hr {{
            border: 0;
            height: 1px;
            background: #d0d7de;
            margin: 30px 0;
        }}
        @media print {{
            body {{ background: #fff; padding: 0; }}
            .container {{ box-shadow: none; padding: 0; max-width: 100%; }}
            .page-break {{ page-break-after: always; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        {body}
    </div>
</body>
</html>
"""
    return full_page

if __name__ == "__main__":
    with open(MD_PATH, "r", encoding="utf-8") as f:
        md_content = f.read()
    html_output = md_to_html(md_content)
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_output)
    print(f"[+] Successfully converted Master VAPT Report to: {HTML_PATH}")
    print("[+] Open this HTML in Chrome/Edge, press Ctrl+P, and click 'Save as PDF' to generate the PDF report!")
