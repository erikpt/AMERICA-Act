"""Export the closing-package year-by-year table from HTF_Model.xlsx (Summary sheet, cached values) to the repo's CSVs.

Run after every rebuild of the workbook, then run make_charts.py. No number is typed here.
"""
import csv
import os

import openpyxl

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ws = openpyxl.load_workbook(os.path.join(ROOT, "Review", "Excel", "HTF_Model.xlsx"), data_only=True)["Summary"]
rows = list(ws.iter_rows(values_only=True))
top = next(i for i, r in enumerate(rows) if r[0] and "HTF finances by year" in str(r[0]))
years = [int(y) for y in rows[top + 1][2:12]]
by = {str(r[0]).strip(): r[2:12] for r in rows[top + 2: top + 40] if r[0] and r[2] is not None}

COLS = [  # csv header, Summary row label
    ("Payer_Share_B", "Payer share (employer)"), ("Individual_Share_B", "Individual share (employee)"),
    ("NonWage_1pct_B", "1% non-wage contribution"), ("SECA_Parity_B", "Self-employed (SECA parity)"),
    ("Retiree_B", "Retiree contribution"), ("Employer_MOE_Above_Payer_B", "Employer MOE floor (above payer share)"),
    ("HI_Payroll_B", "Medicare HI payroll tax"), ("Medicare_BD_GenRev_B", "Medicare Parts B/D general revenue"),
    ("Premiums_Clawback_HITax_B", "Medicare premiums, State clawback, HI benefit tax"), ("Medicaid_CHIP_B", "Medicaid and CHIP (federal + State)"),
    ("ACA_Credits_B", "ACA premium tax credits"), ("Copays_B", "Co-pays (offset)"), ("Total_Inflows_B", "Total inflows"),
    ("Outlays_Within_Cap_B", "Outlays within the Aggregate Outlay Cap"), ("Cap_Reduction_B", "of which cap reduction"),
    ("Surge_TopUp_B", "Surge fund top-up"), ("Total_Outlays_B", "Total outlays"), ("Balance_B", "Operating balance"),
    ("Reserves_B", "Reserves, end of year"), ("Reserve_Months", "Reserves, months of outlays"), ("Bill_Floor_Months", "Bill reserve floor (months)"),
]
cum, run = [], 0.0
for v in by["Operating balance"]:
    run += v
    cum.append(run)


def write(path, last_year):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Year"] + [c for c, _ in COLS[:18]] + ["Cumulative_Balance_B"] + [c for c, _ in COLS[18:]])
        for i, y in enumerate(years):
            if y > last_year:
                break
            g = lambda label: by[label][i]
            vals = [round(g(l), 1) if "Months" not in c else round(g(l), 2) for c, l in COLS]
            w.writerow([y] + vals[:18] + [round(cum[i], 1)] + vals[18:])


write(os.path.join(ROOT, "Financial Modeling", "Staff Budget Scoring", "AMERICA_Act_staff_HTF_2026_2035.csv"), 2035)
write(os.path.join(ROOT, "Financial Modeling", "2026-2033 Fiscal Projections", "AMERICA_Act_projection_2026_2033_coreCPI.csv"), 2033)
print("ok")
