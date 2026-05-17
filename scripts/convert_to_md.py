#!/usr/bin/env python3
"""Convert academic papers (PDF/DOCX) to Markdown for paper-reviewer.

Usage:
    python convert_to_md.py paper.pdf          # outputs paper.md
    python convert_to_md.py paper.docx -o out.md  # outputs out.md
"""

import sys
import os
import argparse
import re


def convert_pdf_pymupdf(filepath: str) -> str:
    """Convert PDF using pymupdf (fitz). Handles complex layouts well."""
    import fitz
    doc = fitz.open(filepath)
    pages = []
    for i, page in enumerate(doc):
        text = page.get_text("text")
        if text.strip():
            pages.append(text.strip())
    doc.close()
    return "\n\n".join(pages)


def convert_pdf_readable(filepath: str) -> str:
    """Fallback: use pdfplumber if available."""
    try:
        import pdfplumber
    except ImportError:
        raise ImportError(
            "No PDF library available. Install one:\n"
            "  pip install pymupdf\n"
            "  pip install pdfplumber"
        )

    pages = []
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text and text.strip():
                pages.append(text.strip())
    return "\n\n".join(pages)


def convert_pdf(filepath: str) -> str:
    """Convert PDF to Markdown, trying available backends."""
    try:
        return convert_pdf_pymupdf(filepath)
    except ImportError:
        return convert_pdf_readable(filepath)


def convert_docx(filepath: str) -> str:
    """Convert DOCX to Markdown using python-docx."""
    from docx import Document

    doc = Document(filepath)
    parts = []

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            parts.append("")
            continue

        style_name = para.style.name if para.style else ""

        if style_name.startswith("Heading"):
            # Extract heading level: "Heading 1" → #
            level_match = re.search(r"\d+", style_name)
            level = int(level_match.group()) if level_match else 1
            level = min(level, 6)
            parts.append("#" * level + " " + text)
        elif style_name.startswith("Title"):
            parts.append("# " + text)
        elif style_name.startswith("Subtitle"):
            parts.append("## " + text)
        else:
            parts.append(text)

    # Process tables if any
    for table in doc.tables:
        parts.append("")  # spacing
        header = "| " + " | ".join(cell.text.strip() for cell in table.rows[0].cells) + " |"
        separator = "|" + "|".join("---" for _ in table.rows[0].cells) + "|"
        parts.append(header)
        parts.append(separator)
        for row in table.rows[1:]:
            row_text = "| " + " | ".join(cell.text.strip() for cell in row.cells) + " |"
            parts.append(row_text)
        parts.append("")

    return "\n".join(parts)


def main():
    parser = argparse.ArgumentParser(
        description="Convert academic paper (PDF/DOCX) to Markdown for review"
    )
    parser.add_argument("input", help="Path to PDF or DOCX file")
    parser.add_argument("-o", "--output", help="Output Markdown path (default: <input>.md)")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    ext = os.path.splitext(args.input)[1].lower()

    if ext == ".pdf":
        md_content = convert_pdf(args.input)
    elif ext in (".docx", ".doc"):
        md_content = convert_docx(args.input)
    else:
        print(f"Error: unsupported format '{ext}'. Supported: .pdf, .docx, .doc", file=sys.stderr)
        sys.exit(1)

    output_path = args.output or (os.path.splitext(args.input)[0] + ".md")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md_content)

    print(f"✓ Converted: {args.input} → {output_path}")


if __name__ == "__main__":
    main()
