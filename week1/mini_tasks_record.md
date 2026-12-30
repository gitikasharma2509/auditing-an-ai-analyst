# Week 1 – Mini Tasks

## Task 1: Read a Balance Sheet

**Company:** Asian Paints Limited  
**Financial Year:** FY 2025–26  
**Statement:** Consolidated Balance Sheet  
**PDF Page:** 232  
**Printed Pages:** 460–461  
**Unit:** ₹ Crore

### Figures extracted

| Particulars | FY26 |
|---|---:|
| Total Assets | 34,534.49 |
| Total Equity | 22,014.98 |
| Total Liabilities | 12,519.51 |
| Total Borrowings | 2,293.26 |

### Calculations

Total Equity = Equity attributable to owners + Non-controlling interests

= 21,371.59 + 643.39 = 22,014.98

Total Liabilities = Total Equity and Liabilities − Total Equity

= 34,534.49 − 22,014.98 = 12,519.51

Total Borrowings = Current Borrowings + Non-current Borrowings

= 1,046.09 + 1,247.17 = 2,293.26

### Balance Sheet Check

Assets = Liabilities + Equity

34,534.49 = 12,519.51 + 22,014.98

**Result:** The accounting equation is satisfied. The balance sheet balances.

## Task 2: Run the First PDF Program

**Company:** Asian Paints Limited  
**Report:** Integrated Annual Report 2025–26  
**PDF file:** `reports/asian_paints_annual_report.pdf`

**Program executed:** `week1/code/02_pdf_first_look.py`

**Output:**
- Total pages: 293
- Successfully opened the PDF.
- Successfully extracted text from the first page, including the company name, address, CIN and report title.

**Result:** The PDF was successfully read using Python and `pdfplumber`.

## Task 3: Save Every Page of the Annual Report

**Company:** Asian Paints Limited  
**PDF:** `reports/asian_paints_annual_report.pdf`

**Program executed:** `week1/code/04_save_pages.py`

**Output:** `Saved 293 pages`

**Output file:** `asian_paints_report_pages.json`

Each page is saved with:
- Its original PDF page number.
- The extracted text from that page.

**Result:** Successfully saved all 293 pages while preserving their PDF page numbers.

## Task 4: Find a Messy Table

**Company:** Asian Paints Limited  
**Report:** Integrated Annual Report 2025–26  
**Section:** Report on Corporate Governance  
**Printed Pages:** 280–281  
**Program used:** `week1/code/03_pdf_table_look.py`

### Observations

The extracted text contained multiple tables and columns mixed together, including:
- Senior Management details.
- Annual General Meeting details.
- Policies and codes.

The original row and column alignment was lost. Some headers became detached from their corresponding values, and some text formatting was distorted.

### What would an AI have to guess?

- Which designation belongs to each senior management employee.
- Which AGM date corresponds to each financial year.
- Which resolutions were passed.
- How the policy names are grouped.

**Conclusion:** Extracting text from a PDF does not always preserve the original table structure. An AI may incorrectly associate values with rows or columns if it relies only on extracted text.

## Task 5: Calculate Financial Ratios

**Company:** Asian Paints Limited  
**Financial Year:** FY 2025–26  
**Scope:** Consolidated  
**Unit:** ₹ Crore

### 1. Net Profit Margin

Formula: (PAT / Revenue from Operations) × 100

= (4,394.69 / 35,583.54) × 100

**Answer: 12.35%**

### 2. Year-on-Year Revenue Growth

Formula: ((FY26 Revenue − FY25 Revenue) / FY25 Revenue) × 100

= ((35,583.54 − 33,905.62) / 33,905.62) × 100

**Answer: 4.95%**

### 3. Debt-to-Equity Ratio

Formula: Total Borrowings / Total Equity

= 2,293.26 / 22,014.98

**Answer: 0.10x**

**Result:** All three financial calculations completed using figures from the annual report.

## Task 6: Create and Verify the Gold-Standard Question Set

**File:** `data/questions.csv`  
**Companies:** Titan Company Limited and Asian Paints Limited

### Verification Results

| Question Type | Count |
|---|---:|
| Numeric | 7 |
| Comparison | 4 |
| Ratio | 3 |
| Text/Disclosure | 3 |
| Trap | 3 |
| **Total** | **20** |

**Missing values:** 0

**Result:** Successfully created and verified 20 gold-standard questions using pandas.

## Task 7: Assignment 1 – Report Detective

### Part A: Spot the Trap
- Questions attempted: 7
- Correct answers: 6/7
- Required score: 5/7
- **Result: Passed**

### Part B: Report Detective Toolkit
Implemented all 7 functions in `starter.py`:

1. `parse_indian_number()`
2. `to_crore()`
3. `yoy_growth()`
4. `net_margin()`
5. `debt_to_equity()`
6. `fiscal_year()`
7. `read_row()`

**Official checker score: 19/19**

All tests passed.

**Files saved:**
- `week1/assignment1_report_detective/starter.py`
- `week1/assignment1_report_detective/checker_result.txt`

**GitHub:** Changes committed and pushed to the personal repository.

**Note:** The checker result is saved as a text file rather than the notebook requested in the assignment instructions.