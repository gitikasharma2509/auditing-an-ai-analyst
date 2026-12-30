import re
from datetime import date

# ---------- Part B: fill in the 7 functions below, then run the checker cell ----------

def parse_indian_number(s):
    s = str(s).strip()

    if s in ["", "-", "–", "—"]:
        return 0.0

    negative = s.startswith("(") and s.endswith(")")

    if negative:
        s = s[1:-1]

    s = s.replace(",", "")
    s = s.replace("₹", "")
    s = s.replace(" ", "")

    number = float(s)

    if negative:
        number = -number

    return number

def to_crore(value, unit):
    conversion = {
        "lakh": 0.01,
        "crore": 1,
        "million": 0.1,
        "billion": 100,
        "lakh crore": 100000
    }

    return float(value) * conversion[unit]

def yoy_growth(this_year, last_year):
    if last_year == 0:
        return None

    growth = ((this_year - last_year) / last_year) * 100

    return round(growth, 2)

def net_margin(pat, revenue):
    return round((pat / revenue) * 100, 2)

def debt_to_equity(borrowings, equity):
    return round(borrowings / equity, 2)

def fiscal_year(d):
    if d.month >= 4:
        year = d.year + 1
    else:
        year = d.year

    return f"FY{year % 100:02d}"

def read_row(line):
    matches = list(re.finditer(r"\(?[\d,]+\)?", line))

    current_year = parse_indian_number(matches[-2].group())
    previous_year = parse_indian_number(matches[-1].group())

    label = line[:matches[-2].start()].strip()

    return (label, current_year, previous_year)
