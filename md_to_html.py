#!/usr/bin/env python3
"""
Convert Markdown CV to HTML (then print to PDF from browser).
Usage: python md_to_pdf.py [input.md] [output.html]
"""

import sys
import subprocess
from pathlib import Path

import markdown


# CSS styling for the CV
CV_STYLE = """
@page {
    margin: 1.5cm;
    size: A4;
}

@media print {
    body { -webkit-print-color-adjust: exact; }
    h2 { page-break-after: avoid; }
    h3 { page-break-after: avoid; }
    ul, ol { page-break-inside: avoid; }
}

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
    font-size: 10pt;
    line-height: 1.4;
    color: #333;
    max-width: 800px;
    margin: 0 auto;
    padding: 20px;
}

h1 {
    font-size: 22pt;
    margin-bottom: 5px;
    color: #1a1a1a;
    border-bottom: 2px solid #2563eb;
    padding-bottom: 5px;
}

h2 {
    font-size: 13pt;
    color: #2563eb;
    margin-top: 15px;
    margin-bottom: 8px;
    border-bottom: 1px solid #e5e7eb;
    padding-bottom: 3px;
}

h3 {
    font-size: 11pt;
    margin-top: 10px;
    margin-bottom: 3px;
    color: #1a1a1a;
}

p {
    margin: 5px 0;
}

ul {
    margin: 5px 0;
    padding-left: 20px;
}

li {
    margin: 3px 0;
}

a {
    color: #2563eb;
    text-decoration: none;
}

strong {
    color: #1a1a1a;
}

em {
    color: #666;
}

hr {
    border: none;
    border-top: 1px solid #e5e7eb;
    margin: 10px 0;
}

code {
    background: #f3f4f6;
    padding: 1px 4px;
    border-radius: 3px;
    font-size: 9pt;
}
"""


def md_to_html(input_file: str, output_file: str | None = None) -> str:
    """Convert markdown file to HTML."""
    input_path = Path(input_file)
    
    if not input_path.exists():
        print(f"Error: File '{input_file}' not found")
        sys.exit(1)
    
    if output_file is None:
        output_file = input_path.stem + ".html"
    
    # Read markdown content
    md_content = input_path.read_text(encoding="utf-8")
    
    # Convert markdown to HTML
    html_content = markdown.markdown(
        md_content,
        extensions=['tables', 'fenced_code', 'toc']
    )
    
    # Wrap in full HTML document
    full_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Danil Zilov - CV</title>
    <style>{CV_STYLE}</style>
</head>
<body>
{html_content}
</body>
</html>
"""
    
    # Write HTML file
    Path(output_file).write_text(full_html, encoding="utf-8")
    print(f"✅ Created: {output_file}")
    print(f"   Open in browser and press Cmd+P to print to PDF")
    
    return output_file


def open_in_browser(html_file: str) -> None:
    """Open HTML file in default browser."""
    subprocess.run(["open", html_file])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        # Default: convert Zilov_CV_v7.md
        input_file = Path(__file__).parent / "Zilov_CV_v7.md"
        html_file = md_to_html(str(input_file))
        open_in_browser(html_file)
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
        html_file = md_to_html(input_file, output_file)
        if "--open" in sys.argv or "-o" in sys.argv:
            open_in_browser(html_file)
