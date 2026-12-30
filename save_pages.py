import pdfplumber
import json

pdf_path = "reports/company_annual_report.pdf"

pages = []

with pdfplumber.open(pdf_path) as pdf:
    for i, page in enumerate(pdf.pages):
        text = page.extract_text() or ""
        pages.append({
            "page": i + 1,
            "text": text
        })

with open("report_pages.json", "w", encoding="utf-8") as f:
    json.dump(pages, f, ensure_ascii=False, indent=2)

print("Saved", len(pages), "pages")