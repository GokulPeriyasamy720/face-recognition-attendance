#!/usr/bin/env python3
"""
PDF Documentation Generator for AI Attendance System
Converts Markdown documentation to PDF format
"""

import os
import sys
from datetime import datetime

def install_dependencies():
    """Install required dependencies for PDF generation"""
    print("Installing PDF generation dependencies...")
    os.system("pip install markdown pdfkit weasyprint")

def generate_pdf_with_weasyprint():
    """Generate PDF using WeasyPrint (recommended)"""
    try:
        import markdown
        from weasyprint import HTML, CSS
        
        # Read markdown file
        with open('DOCUMENTATION.md', 'r', encoding='utf-8') as f:
            markdown_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown.markdown(markdown_content, extensions=['tables', 'toc'])
        
        # Add CSS styling
        css_style = """
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 800px;
            margin: 0 auto;
            padding: 40px 20px;
        }
        
        h1, h2, h3, h4, h5, h6 {
            color: #2c3e50;
            margin-top: 2em;
            margin-bottom: 1em;
            font-weight: 600;
        }
        
        h1 {
            font-size: 2.5em;
            text-align: center;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            margin-bottom: 2em;
        }
        
        h2 {
            font-size: 2em;
            border-bottom: 2px solid #ecf0f1;
            padding-bottom: 5px;
        }
        
        h3 {
            font-size: 1.5em;
            color: #34495e;
        }
        
        code {
            background-color: #f8f9fa;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Monaco', 'Menlo', monospace;
            font-size: 0.9em;
        }
        
        pre {
            background-color: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            border-left: 4px solid #3498db;
        }
        
        pre code {
            background: none;
            padding: 0;
        }
        
        blockquote {
            border-left: 4px solid #3498db;
            margin: 1.5em 0;
            padding: 0.5em 1.5em;
            background-color: #f8f9fa;
            color: #7f8c8d;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 1.5em 0;
        }
        
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        
        th {
            background-color: #3498db;
            color: white;
            font-weight: 600;
        }
        
        tr:nth-child(even) {
            background-color: #f8f9fa;
        }
        
        ul, ol {
            padding-left: 2em;
        }
        
        li {
            margin-bottom: 0.5em;
        }
        
        a {
            color: #3498db;
            text-decoration: none;
        }
        
        a:hover {
            text-decoration: underline;
        }
        
        .toc {
            background-color: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 5px;
            padding: 20px;
            margin-bottom: 2em;
        }
        
        .toc h2 {
            margin-top: 0;
            text-align: center;
            color: #2c3e50;
        }
        
        .toc ul {
            list-style-type: none;
            padding-left: 0;
        }
        
        .toc li {
            margin-bottom: 0.5em;
        }
        
        .toc a {
            color: #3498db;
            font-weight: 500;
        }
        
        .page-break {
            page-break-before: always;
        }
        
        .header {
            text-align: center;
            margin-bottom: 3em;
        }
        
        .footer {
            text-align: center;
            margin-top: 3em;
            color: #7f8c8d;
            font-size: 0.9em;
        }
        
        @page {
            margin: 2cm;
            @bottom-center {
                content: counter(page);
                font-size: 10pt;
                color: #7f8c8d;
            }
        }
        """
        
        # Create complete HTML document
        full_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>AI Face Recognition Attendance System - Documentation</title>
            <style>{css_style}</style>
        </head>
        <body>
            <div class="header">
                <h1>AI Face Recognition Attendance System</h1>
                <p><strong>Complete Documentation</strong></p>
                <p>Generated on {datetime.now().strftime('%B %d, %Y')}</p>
            </div>
            {html_content}
            <div class="footer">
                <p>© 2026 AI Attendance System. All rights reserved.</p>
                <p>Document Version: 1.0.0</p>
            </div>
        </body>
        </html>
        """
        
        # Generate PDF
        html_doc = HTML(string=full_html)
        css_doc = CSS(string=css_style)
        
        pdf_filename = 'AI_Attendance_System_Documentation.pdf'
        html_doc.write_pdf(pdf_filename, stylesheets=[css_doc])
        
        print(f"✅ PDF generated successfully: {pdf_filename}")
        return True
        
    except ImportError:
        print("❌ WeasyPrint not installed. Please run: pip install weasyprint")
        return False
    except Exception as e:
        print(f"❌ Error generating PDF with WeasyPrint: {e}")
        return False

def generate_pdf_with_pdfkit():
    """Alternative PDF generation using pdfkit"""
    try:
        import markdown
        import pdfkit
        
        # Read markdown file
        with open('DOCUMENTATION.md', 'r', encoding='utf-8') as f:
            markdown_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown.markdown(markdown_content, extensions=['tables', 'toc'])
        
        # Add HTML structure
        full_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>AI Face Recognition Attendance System - Documentation</title>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; margin: 40px; }}
                h1 {{ color: #2c3e50; text-align: center; }}
                h2 {{ color: #34495e; border-bottom: 2px solid #ecf0f1; }}
                code {{ background: #f8f9fa; padding: 2px 6px; border-radius: 3px; }}
                pre {{ background: #f8f9fa; padding: 15px; border-radius: 5px; overflow-x: auto; }}
                table {{ width: 100%; border-collapse: collapse; }}
                th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
                th {{ background: #3498db; color: white; }}
            </style>
        </head>
        <body>
            <h1>AI Face Recognition Attendance System</h1>
            <p><strong>Complete Documentation</strong></p>
            <p>Generated on {datetime.now().strftime('%B %d, %Y')}</p>
            <hr>
            {html_content}
        </body>
        </html>
        """
        
        # Generate PDF
        options = {
            'page-size': 'A4',
            'margin-top': '2cm',
            'margin-right': '2cm',
            'margin-bottom': '2cm',
            'margin-left': '2cm',
            'encoding': "UTF-8",
            'no-outline': None
        }
        
        pdf_filename = 'AI_Attendance_System_Documentation.pdf'
        pdfkit.from_string(full_html, pdf_filename, options=options)
        
        print(f"✅ PDF generated successfully: {pdf_filename}")
        return True
        
    except ImportError:
        print("❌ pdfkit not installed. Please run: pip install pdfkit")
        return False
    except Exception as e:
        print(f"❌ Error generating PDF with pdfkit: {e}")
        return False

def create_simple_html_version():
    """Create a simple HTML version as fallback"""
    try:
        import markdown
        
        # Read markdown file
        with open('DOCUMENTATION.md', 'r', encoding='utf-8') as f:
            markdown_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown.markdown(markdown_content, extensions=['tables', 'toc'])
        
        # Create HTML file
        html_filename = 'AI_Attendance_System_Documentation.html'
        
        html_template = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <title>AI Face Recognition Attendance System - Documentation</title>
            <style>
                body {{ 
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                    line-height: 1.6; 
                    max-width: 1000px; 
                    margin: 0 auto; 
                    padding: 20px;
                    background-color: #f8f9fa;
                }}
                .container {{
                    background: white;
                    padding: 40px;
                    border-radius: 10px;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                }}
                h1 {{ 
                    color: #2c3e50; 
                    text-align: center; 
                    border-bottom: 3px solid #3498db;
                    padding-bottom: 10px;
                }}
                h2 {{ 
                    color: #34495e; 
                    border-bottom: 2px solid #ecf0f1;
                    padding-bottom: 5px;
                    margin-top: 2em;
                }}
                h3 {{ color: #3498db; }}
                code {{ 
                    background: #f8f9fa; 
                    padding: 2px 6px; 
                    border-radius: 3px; 
                    font-family: 'Courier New', monospace;
                    border: 1px solid #e9ecef;
                }}
                pre {{ 
                    background: #2c3e50; 
                    color: #ecf0f1;
                    padding: 20px; 
                    border-radius: 5px; 
                    overflow-x: auto;
                    border-left: 4px solid #3498db;
                }}
                pre code {{
                    background: none;
                    border: none;
                    color: inherit;
                }}
                table {{ 
                    width: 100%; 
                    border-collapse: collapse; 
                    margin: 1.5em 0;
                    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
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
                blockquote {{
                    border-left: 4px solid #3498db;
                    margin: 1.5em 0;
                    padding: 1em 1.5em;
                    background: #f8f9fa;
                    color: #7f8c8d;
                    border-radius: 0 5px 5px 0;
                }}
                .download-btn {{
                    display: inline-block;
                    background: #3498db;
                    color: white;
                    padding: 12px 24px;
                    text-decoration: none;
                    border-radius: 5px;
                    margin: 20px 0;
                    font-weight: 600;
                }}
                .download-btn:hover {{
                    background: #2980b9;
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
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>AI Face Recognition Attendance System</h1>
                    <p><strong>Complete Documentation</strong></p>
                    <p>Generated on {datetime.now().strftime('%B %d, %Y')}</p>
                    <a href="DOCUMENTATION.md" class="download-btn">📄 Download Markdown Version</a>
                </div>
                {html_content}
                <div class="footer">
                    <p>© 2026 AI Attendance System. All rights reserved.</p>
                    <p>Document Version: 1.0.0</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        with open(html_filename, 'w', encoding='utf-8') as f:
            f.write(html_template)
        
        print(f"✅ HTML documentation created: {html_filename}")
        print(f"📁 You can open this file in any browser and print/save as PDF")
        return True
        
    except Exception as e:
        print(f"❌ Error creating HTML version: {e}")
        return False

def main():
    """Main function to generate PDF documentation"""
    print("🚀 AI Attendance System - PDF Documentation Generator")
    print("=" * 60)
    
    # Check if documentation file exists
    if not os.path.exists('DOCUMENTATION.md'):
        print("❌ DOCUMENTATION.md file not found!")
        return
    
    print("📄 Found documentation file")
    
    # Try different PDF generation methods
    success = False
    
    # Method 1: WeasyPrint (best quality)
    print("\n🔧 Trying WeasyPrint...")
    if generate_pdf_with_weasyprint():
        success = True
    
    # Method 2: pdfkit (alternative)
    if not success:
        print("\n🔧 Trying pdfkit...")
        if generate_pdf_with_pdfkit():
            success = True
    
    # Method 3: HTML fallback
    if not success:
        print("\n🔧 Creating HTML version as fallback...")
        if create_simple_html_version():
            print("\n📋 HTML version created successfully!")
            print("💡 You can open the HTML file in browser and print to PDF")
    
    if success:
        print("\n✅ Documentation generation completed!")
        print("📁 Check your project directory for the documentation files")
    else:
        print("\n❌ All PDF generation methods failed")
        print("💡 Please install one of the following:")
        print("   pip install weasyprint")
        print("   pip install pdfkit")
        print("   Or use the HTML version and print to PDF manually")

if __name__ == "__main__":
    main()
