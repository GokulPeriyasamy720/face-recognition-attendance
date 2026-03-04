#!/usr/bin/env python3
"""
Documentation Generator for AI Attendance System
Creates HTML documentation that can be printed to PDF
"""

import os
from datetime import datetime

def create_documentation():
    """Create HTML documentation"""
    
    # Read the markdown documentation
    try:
        with open('DOCUMENTATION.md', 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print("Error: DOCUMENTATION.md not found!")
        return False
    
    # Create HTML documentation
    html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>AI Face Recognition Attendance System - Documentation</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 900px;
            margin: 0 auto;
            padding: 40px 20px;
            background: white;
        }}
        
        h1 {{
            color: #2c3e50;
            text-align: center;
            font-size: 2.5em;
            margin-bottom: 0.5em;
            border-bottom: 3px solid #3498db;
            padding-bottom: 15px;
        }}
        
        .subtitle {{
            text-align: center;
            color: #7f8c8d;
            margin-bottom: 3em;
            font-size: 1.2em;
        }}
        
        h2 {{
            color: #34495e;
            font-size: 1.8em;
            border-bottom: 2px solid #ecf0f1;
            padding-bottom: 8px;
            margin-top: 2.5em;
            margin-bottom: 1.2em;
        }}
        
        h3 {{
            color: #3498db;
            font-size: 1.4em;
            margin-top: 2em;
            margin-bottom: 1em;
        }}
        
        h4 {{
            color: #2c3e50;
            font-size: 1.2em;
            margin-top: 1.5em;
            margin-bottom: 0.8em;
        }}
        
        p {{
            margin-bottom: 1em;
            text-align: justify;
        }}
        
        code {{
            background: #f8f9fa;
            padding: 3px 6px;
            border-radius: 4px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            border: 1px solid #e9ecef;
            color: #e83e8c;
        }}
        
        pre {{
            background: #2c3e50;
            color: #ecf0f1;
            padding: 20px;
            border-radius: 8px;
            overflow-x: auto;
            border-left: 4px solid #3498db;
            margin: 1.5em 0;
        }}
        
        pre code {{
            background: none;
            border: none;
            color: inherit;
            padding: 0;
        }}
        
        blockquote {{
            border-left: 4px solid #3498db;
            margin: 1.5em 0;
            padding: 1em 1.5em;
            background: #f8f9fa;
            color: #7f8c8d;
            border-radius: 0 8px 8px 0;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 1.5em 0;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        th, td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }}
        
        th {{
            background: #3498db;
            color: white;
            font-weight: 600;
        }}
        
        tr:nth-child(even) {{
            background: #f8f9fa;
        }}
        
        ul, ol {{
            padding-left: 2em;
            margin-bottom: 1em;
        }}
        
        li {{
            margin-bottom: 0.5em;
        }}
        
        a {{
            color: #3498db;
            text-decoration: none;
            font-weight: 500;
        }}
        
        a:hover {{
            text-decoration: underline;
        }}
        
        .toc {{
            background: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 8px;
            padding: 25px;
            margin: 2em 0;
        }}
        
        .toc h2 {{
            margin-top: 0;
            text-align: center;
            color: #2c3e50;
            border-bottom: none;
        }}
        
        .toc ul {{
            list-style-type: none;
            padding-left: 0;
        }}
        
        .toc li {{
            margin-bottom: 0.8em;
        }}
        
        .toc a {{
            color: #3498db;
            font-weight: 500;
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 3em;
        }}
        
        .footer {{
            text-align: center;
            margin-top: 3em;
            color: #7f8c8d;
            border-top: 1px solid #ecf0f1;
            padding-top: 20px;
            font-size: 0.9em;
        }}
        
        .info-box {{
            background: #e3f2fd;
            border-left: 4px solid #2196f3;
            padding: 15px;
            margin: 1.5em 0;
            border-radius: 0 8px 8px 0;
        }}
        
        .warning-box {{
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 15px;
            margin: 1.5em 0;
            border-radius: 0 8px 8px 0;
        }}
        
        @media print {{
            body {{
                font-size: 12pt;
            }}
            
            .container {{
                padding: 20px 0;
            }}
            
            h1 {{
                font-size: 2em;
            }}
            
            h2 {{
                font-size: 1.5em;
            }}
            
            h3 {{
                font-size: 1.3em;
            }}
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>AI Face Recognition Attendance System</h1>
        <div class="subtitle">
            <strong>Complete Technical Documentation</strong><br>
            Generated on {datetime.now().strftime('%B %d, %Y')}<br>
            Version 1.0.0
        </div>
    </div>
    
    <div class="toc">
        <h2>Table of Contents</h2>
        <ul>
            <li><a href="#overview">1. System Overview</a></li>
            <li><a href="#architecture">2. System Architecture</a></li>
            <li><a href="#installation">3. Installation Guide</a></li>
            <li><a href="#user-guide">4. User Manual</a></li>
            <li><a href="#technical">5. Technical Documentation</a></li>
            <li><a href="#api">6. API Reference</a></li>
            <li><a href="#troubleshooting">7. Troubleshooting</a></li>
            <li><a href="#maintenance">8. Maintenance</a></li>
        </ul>
    </div>
    
    <div class="content">
        {process_content(content)}
    </div>
    
    <div class="footer">
        <p><strong>AI Attendance System Documentation</strong></p>
        <p>Copyright 2026 AI Attendance System. All rights reserved.</p>
        <p>For technical support, please contact the development team.</p>
    </div>
</body>
</html>
    """
    
    # Write HTML file
    html_filename = 'AI_Attendance_System_Documentation.html'
    with open(html_filename, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return html_filename

def process_content(content):
    """Process markdown content and convert to HTML"""
    import re
    
    # Add section IDs
    content = re.sub(r'^# (.*?)$', r'<h1 id="overview">\1</h1>', content, flags=re.MULTILINE)
    content = re.sub(r'^## (.*?)$', r'<h2 id="\1">\1</h2>', content, flags=re.MULTILINE)
    content = re.sub(r'^### (.*?)$', r'<h3 id="\1">\1</h3>', content, flags=re.MULTILINE)
    content = re.sub(r'^#### (.*?)$', r'<h4 id="\1">\1</h4>', content, flags=re.MULTILINE)
    
    # Convert formatting
    content = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', content)
    content = re.sub(r'\*(.*?)\*', r'<em>\1</em>', content)
    
    # Convert code blocks
    content = re.sub(r'```(.*?)```', r'<pre><code>\1</code></pre>', content, flags=re.DOTALL)
    content = re.sub(r'`(.*?)`', r'<code>\1</code>', content)
    
    # Convert links
    content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', content)
    
    # Convert tables to simple format
    content = re.sub(r'\|.*?\|', lambda m: convert_table_row(m.group()), content)
    
    # Convert lists to paragraphs
    lines = content.split('\n')
    html_lines = []
    
    for line in lines:
        if line.strip().startswith('- '):
            html_lines.append(f'<li>{line[2:]}</li>')
        elif line.strip().startswith('1. '):
            html_lines.append(f'<li>{line[3:]}</li>')
        elif line.strip():
            if not any(line.startswith(prefix) for prefix in ['<h', '<pre', '<li', '<table', '<tr', '<td', '<th']):
                html_lines.append(f'<p>{line}</p>')
            else:
                html_lines.append(line)
        else:
            html_lines.append('<br>')
    
    return '\n'.join(html_lines)

def convert_table_row(row):
    """Convert table row to HTML"""
    cells = [cell.strip() for cell in row.split('|')[1:-1]]
    if all('---' in cell for cell in cells):
        return ''  # Skip separator rows
    return '<tr>' + ''.join(f'<td>{cell}</td>' for cell in cells) + '</tr>'

def main():
    """Main function"""
    print("AI Attendance System Documentation Generator")
    print("=" * 50)
    
    # Create documentation
    html_file = create_documentation()
    
    if html_file:
        print(f"SUCCESS: HTML documentation created: {html_file}")
        print("\nTo create PDF:")
        print("1. Open the HTML file in your browser")
        print("2. Press Ctrl+P (Print)")
        print("3. Select 'Save as PDF'")
        print("4. Choose paper size A4")
        print("5. Click 'Save'")
        
        print(f"\nFile location: {os.path.abspath(html_file)}")
        
        # Try to open the file
        try:
            os.startfile(html_file)
            print("Documentation opened in default browser")
        except:
            print("Please open the HTML file manually in your browser")
    else:
        print("FAILED: Could not create documentation")

if __name__ == "__main__":
    main()
