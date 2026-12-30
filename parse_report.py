import pdfplumber

pdf_path = "reports/asian_paints_annual_report.pdf"

with pdfplumber.open(pdf_path) as pdf:
    for i, page in enumerate(pdf.pages):
        text = page.extract_text() or ""

        if (
            "PROFIT AFTER TAX" in text.upper()
            and "30,621.70" in text
            and "4,244.17" in text
        ):
            print("Standalone P&L found on PDF page:", i + 1)