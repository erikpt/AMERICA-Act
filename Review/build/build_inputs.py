"""Build Review/Excel/Sourced_Inputs.xlsx from the three sourced ledgers.

Ledger CSVs are copied verbatim (numeric 'value' cells become real numbers).
Key_Inputs is a curated cross-walk: repo-assumed value vs sourced value, with live
difference formulas. Repo values come from the repo's own Financial Modeling docs.
"""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, NamedStyle, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / "Review" / "working"
OUT = ROOT / "Review" / "Excel" / "Sourced_Inputs.xlsx"
LEDGERS = [
    ("Ledger_Spending", "inputs_spending.csv"),
    ("Ledger_Revenue", "inputs_revenue.csv"),
    ("Ledger_PricesSavings", "inputs_prices_savings.csv"),
    ("Ledger_ModelGaps", "inputs_model_gaps.csv"),
]
COLS = ["id", "category", "description", "value", "unit", "period", "source_name", "source_url",
        "table_or_page", "vintage", "retrieved", "confidence", "notes"]
WIDTHS = {"id": 24, "category": 16, "description": 48, "value": 12, "unit": 14, "period": 18,
          "source_name": 34, "source_url": 40, "table_or_page": 30, "vintage": 24, "retrieved": 11,
          "confidence": 11, "notes": 60}


def to_num(s):
    try:
        return float(s.replace(",", ""))
    except (ValueError, AttributeError):
        return None


def load_all():
    data = {}
    for _, fn in LEDGERS:
        with open(WORK / fn, newline="") as f:
            rows = list(csv.DictReader(f))
        data[fn] = rows
    return data


def styles(wb):
    s = {}
    for name, color, bold in [("Input", "0000FF", False), ("Formula", "000000", False),
                              ("Link", "008000", False), ("Hdr", "000000", True)]:
        ns = NamedStyle(name=name)
        ns.font = Font(name="Calibri", size=10, color=color, bold=bold)
        ns.alignment = Alignment(vertical="top", wrap_text=(name == "Hdr"))
        if name == "Hdr":
            ns.fill = PatternFill("solid", fgColor="D9E1F2")
        wb.add_named_style(ns)
        s[name] = name
    return s


def title(ws, text, units):
    ws["A1"] = text
    ws["A1"].font = Font(size=14, bold=True)
    ws["A2"] = units
    ws["A2"].font = Font(italic=True, size=9, color="595959")


# Curated Key_Inputs: (ledger file, ledger ID, repo value or None, repo source/remark).
# Repo values are what the repo's Financial Modeling docs assume for the same concept.
KEY = [
    ("inputs_revenue.csv", "DER_WS_2026", 13306.67, "Implied base: MOE $665.3B / 5% (BOTE); CSV 2028 MOE implies 13,306.67"),
    ("inputs_revenue.csv", "OMB_WS_2026", 13306.67, "Same implied base"),
    ("inputs_revenue.csv", "SSA_NETCOMP_2023", None, "W-2 basis (scaled to 2026 in model for low bound)"),
    ("inputs_revenue.csv", "DER_COMP_2026", None, "Possible origin of $2,617B (16.33% x ~16T) - unconfirmed"),
    ("inputs_revenue.csv", "MODEL_BASE", 13306.67, "Ledger's rounded reading of the repo base"),
    ("inputs_revenue.csv", "DER_EMP_RATE_2026", 12.6678, "Repo implied employer rate (2,617 - 7% x base)/base"),
    ("inputs_revenue.csv", "DER_EMP_RATE_nominal", 12.6678, "Low bound (thresholds not deflated)"),
    ("inputs_revenue.csv", "DER_EMP_RATE_AGI", 12.6678, "High bound (AGI-keyed reading)"),
    ("inputs_revenue.csv", "DER_REV_nipa2026_perworker", 2617, "Repo AMERICA payroll 2026"),
    ("inputs_revenue.csv", "DER_REV_modelbase_perworker", 2617, "Repo AMERICA payroll 2026"),
    ("inputs_revenue.csv", "DER_REV_w2base_perworker", 2617, "Repo AMERICA payroll 2026"),
    ("inputs_revenue.csv", "MEPS_WORKERS_<105", 0, "Repo applies 7% to all wages; notes: these earners hold 1.03% of wages"),
    ("inputs_revenue.csv", "DER_SSA_LT105_INDIV", 0, "Individual test (2.0% of wages) - high bound for exemption"),
    ("inputs_revenue.csv", "DER_SECA_BASE", 0, "SECA not in repo inflow table"),
    ("inputs_revenue.csv", "DER_NONWAGE_1PCT", 0, "1% non-wage contribution not in repo (value is a range)"),
    ("inputs_revenue.csv", "DER_ER_ESI_2026", 998, "Repo full-rate MOE 7.5% x base"),
    ("inputs_revenue.csv", "DER_ER_ESI_PCT_WS_2026", 7.5, "Repo MOE full rate (% of payroll)"),
    ("inputs_spending.csv", "MCR-011", 413, "Repo HI payroll"),
    ("inputs_spending.csv", "MCR-012", 0, "HI income from taxation of SS benefits - not in repo or bill"),
    ("inputs_spending.csv", "MCR-010", 225, "Repo HI opening reserve"),
    ("inputs_spending.csv", "MCR-015", 225, "End-2026 projection (high bound)"),
    ("inputs_spending.csv", "MCR-147", 750, "Repo Parts B/D general revenue"),
    ("inputs_spending.csv", "MCR-146", None, "Context: total B+D spending (repo's 750 sits between)"),
    ("inputs_spending.csv", "NHE-072", 950, "Repo Medicaid MOE (fed+state)"),
    ("inputs_spending.csv", "NHE-540", 0, "CHIP not in repo MOE"),
    ("inputs_spending.csv", "MCD-001", 950, "FY2024 actual (repo ~ this vintage)"),
    ("inputs_spending.csv", "NHE-008", 5900, "Repo NHE 2026"),
    ("inputs_spending.csv", "NHE-152", 5015, "Repo essential base 85% x 5,900"),
    ("inputs_spending.csv", "NHE-418", 85, "Repo essential share (%)"),
    ("inputs_spending.csv", "NHEP-036", 0, "VA - repo does not remove from base"),
    ("inputs_spending.csv", "NHEP-030", 0, "DoD - repo does not remove from base"),
    ("inputs_spending.csv", "NHEP-042", 0, "IHS - repo does not remove from base"),
    ("inputs_spending.csv", "NHE-088", None, "CHIP+DoD+VA 2026 (VA+DoD = this - CHIP)"),
    ("inputs_spending.csv", "CBO-062", 2306, "Repo baseline federal health outlays 2026"),
    ("inputs_spending.csv", "CBO-097", 29004, "Repo 10-yr baseline"),
    ("inputs_spending.csv", "CBO-099", 5.0, "Repo baseline growth %/yr"),
    ("inputs_spending.csv", "CPI-012", 2.2, "Repo Core CPI (4.7% cap - 2.5pp)"),
    ("inputs_spending.csv", "CPI-134", 2.2, "Repo Core CPI vs CBO 2025-34 avg"),
    ("inputs_spending.csv", "CPI-132", None, "CMS NHE trend 2025-34"),
    ("inputs_spending.csv", "POP-015", None, "Persons per tax unit in co-pay microsim"),
    ("inputs_revenue.csv", "SOI_RETURNS_ALL", 130, "Repo microsim tax units (M)"),
    ("inputs_revenue.csv", "SOI_N_<75k", 78, "Repo units low tier (M)"),
    ("inputs_revenue.csv", "SOI_AVGAGI_<75k", 45000, "Repo avg AGI low tier"),
    ("inputs_revenue.csv", "SOI_N_75k-200k", 39, "Repo units mid tier (M)"),
    ("inputs_revenue.csv", "SOI_AVGAGI_75k-200k", 120000, "Repo avg AGI mid tier"),
    ("inputs_revenue.csv", "SOI_N_200k-500k", 10.4, "Repo units high tier (M)"),
    ("inputs_revenue.csv", "SOI_AVGAGI_200k-500k", 280000, "Repo avg AGI high tier"),
    ("inputs_revenue.csv", "SOI_N_>500k", 2.6, "Repo units very-high tier (M)"),
    ("inputs_revenue.csv", "SOI_AVGAGI_>500k", 1200000, "Repo avg AGI very-high tier"),
    ("inputs_revenue.csv", "MEPS_SHARE_316", None, "Preventive or pediatric share of OB+OP visits (exempt)"),
    ("inputs_prices_savings.csv", "AD-18", 150, "Repo admin simplification"),
    ("inputs_prices_savings.csv", "AD-19", 150, "Repo admin simplification"),
    ("inputs_prices_savings.csv", "AD-22", None, "Payer-side admin pool"),
    ("inputs_prices_savings.csv", "AD-23", None, "Repo's own 6% HTF admin load"),
    ("inputs_prices_savings.csv", "NB-12", None, "Claimed admin+profit with no payer-side source"),
    ("inputs_prices_savings.csv", "AD-24", 30, "Repo insurer profit"),
    ("inputs_prices_savings.csv", "DS-23", 100, "Repo drug base 60 + expansion 40"),
    ("inputs_prices_savings.csv", "DS-40", 60, "Repo site-neutral"),
    ("inputs_prices_savings.csv", "CG-34", 90, "Repo global budgets vs Maryland scale-up A"),
    ("inputs_prices_savings.csv", "CG-36", 90, "Repo global budgets vs scale-up C"),
    ("inputs_prices_savings.csv", "RU-28", 75, "Repo rural bonus (no basis in bill)"),
    ("inputs_prices_savings.csv", "PR-44", 0, "Repricing not modeled in repo"),
    ("inputs_prices_savings.csv", "PR-45", 0, "Repricing not modeled in repo"),
    ("inputs_prices_savings.csv", "PR-47", None, "Hospital margin at 100% Medicare"),
    ("inputs_prices_savings.csv", "AD-09", 0, "Induced demand not modeled in repo"),
    ("inputs_prices_savings.csv", "AD-35", 0, "Induced demand not modeled in repo (% of costs)"),
    ("inputs_prices_savings.csv", "AD-06", 6.0, "Repo HTF admin rate (%)"),
    ("inputs_prices_savings.csv", "CG-16", None, "Gap trend vs CPI+0.5"),
    ("inputs_model_gaps.csv", "GAP-CBO-WS-2026", 13306.67, "Repo implied payroll base; CBO used as the wage GROWTH index (level stays BEA)"),
    ("inputs_model_gaps.csv", "GAP-CBO-WS-2035", 19774.97, "Repo base grown 4.5%/yr to 2035 (13,306.67 x 1.045^9)"),
    ("inputs_model_gaps.csv", "GAP-CBO56811-OPT3-SUPPLY", 0, "Induced demand central (% of PHC); repo has none"),
    ("inputs_model_gaps.csv", "GAP-CBO56811-OPT2-SUPPLY", 0, "Induced demand low (% of PHC)"),
    ("inputs_spending.csv", "CBO-050", 0, "ACA premium tax credits redirected by §16(c); not in repo"),
    ("inputs_spending.csv", "NHE-312", 0, "OTC / other non-durables: excluded from base in model; repo includes them"),
    ("inputs_spending.csv", "MCR-067", 0, "Part B premiums (switchable inflow, default off)"),
    ("inputs_spending.csv", "MCR-105", 0, "Part D premiums (switchable inflow, default off)"),
    ("inputs_spending.csv", "MCD-006", None, "Federal share used to split Medicaid (state share indexed to Core CPI)"),
    ("inputs_revenue.csv", "DER_F_2023_2026", None, "Deflates 2026 bracket thresholds to 2023 $ for the SSA bins"),
    ("inputs_revenue.csv", "DER_105FPL_1", None, "Exemption Amount 2026 (105% of one-person FPL)"),
    ("inputs_model_gaps.csv", "GAP-SSA-BINS-2023", None, "59-bin wage distribution embedded in HTF_Model Wage_Dist"),
    ("inputs_model_gaps.csv", "GAP-SSA-DEFCOMP-2023", 0, "Elective deferrals excluded from Covered Compensation (closing package); repo has no exclusion"),
    ("inputs_model_gaps.csv", "GAP-SOI-PENSION-TY2023", 0, "Retiree contribution base (pensions); not in repo"),
    ("inputs_model_gaps.csv", "GAP-SOI-IRA-TY2023", 0, "Retiree contribution base (IRA distributions); not in repo"),
]

# What each UNVERIFIED / empty ledger row would have fed, and what the model does instead.
BLOCKS = {
    "CBO_WS_2026": "Filled from CBO open data: inputs_model_gaps.csv GAP-CBO-WS-2026..2035 (used as the wage growth index).",
    "SSA_WAGESTATS_2025": "Newer wage distribution for the effective employer rate. Model uses 2023 distribution with deflated thresholds (DER_EMP_RATE_2026).",
    "BLS_WORKERS_100_150": "Not used.",
    "MEPSIC_OFFER_2025": "Not used.",
    "TREAS_ESI_EXCL_FY2026": "Federal-budget effect of ending the ESI exclusion. Federal view not re-scored with sourced values.",
    "CBO_ESI_SUBSIDY": "Same as above.",
    "HI_PAYROLL_2026": "Superseded by MCR-011 (Trustees Table III.B4, High) in the spending ledger.",
    "CE_HEALTH_QUINTILE": "Alternative co-pay calibration. Not needed.",
    "MEPS_AMBULANCE": "Ambulance co-pays omitted from the bottom-up co-pay microsim (understates co-pays slightly).",
    "PR-09": "Qualitative (text) row, no numeric value. Not used.",
    "CG-28": "Qualitative finding (PA Rural Health Model produced no savings). Context for the global-budget low bound only.",
    "CPI_CORE_2025M10":"Not published (2025 appropriations lapse). Annual averages from CBO/BLS rows used instead.",
    "ENR-146": "Coverage-expansion sizing. Induced demand is modeled as % of base (AD-09/AD-35) instead.",
    "ENR-147": "Same as above.",
    "CBO-112": "Federal subsidy incl. tax exclusion. Federal view not re-scored.",
    "VA-001": "VA level. NHE VA spending (NHEP-036 and NHE-088 less CHIP) used instead.",
    "KFF-001": "Not used (MACPAC/NHE sponsor rows used).",
    "CG-19": "Long-run excess cost growth cross-check. CMS NHE trend used.",
    "AD-08": "CBO provider-rate cut cross-check of repricing. PR-35..PR-45 used instead.",
    "AD-10": "Not used.",
    "DS-15": "Cycle-3 negotiated savings. Drug lever range from notes/DS-23 instead.",
    "RU-24": "Rural per-capita ratio. Rural bonus per bill = $0; high bound RU-28 relies on an assumed 0.95 ratio.",
}


def main():
    data = load_all()
    index = {}
    for fn, rows in data.items():
        for r in rows:
            index[(fn, r["id"])] = r

    wb = Workbook()
    styles(wb)
    ws = wb.active
    ws.title = "README"
    title(ws, "AMERICA Act review - Sourced Inputs", "Companion to HTF_Model.xlsx. $ billions unless the unit column says otherwise.")
    lines = [
        ("What", "All sourced figures used to audit the repo's financial model, plus a curated cross-walk against the repo's own assumptions."),
        ("Sheets", "Key_Inputs: curated repo-vs-sourced table (difference and % difference are live formulas)."),
        ("", "Ledger_Spending / Ledger_Revenue / Ledger_PricesSavings: the three ledger CSVs copied verbatim (value column converted to numbers where numeric)."),
        ("", "Ledger_ModelGaps: inputs_model_gaps.csv - figures the three ledgers lacked (CBO wages path; CBO WP 2020-08 induced demand), same 13 columns."),
        ("", "Unverified: every UNVERIFIED or empty-value ledger row and what it would have fed."),
        ("Sources", "Review/working/inputs_spending.csv, inputs_revenue.csv, inputs_prices_savings.csv and their *_notes.md files (retrieved 2026-11-29)."),
        ("Vintages", "CMS NHE projections 2025-2034 (June 2026); 2026 Medicare Trustees Report (2026-06-09, intermediate); CBO Feb 2026 baseline; BEA NIPA (file modified 2026-11-25); IRS SOI TY2023; SSA 2023 wage statistics; MEPS 2024 (HC-256); RAND Round 5.1; MedPAC 2026."),
        ("Repo values", "From the repo's Financial Modeling/*.md and *.csv. Implied values (e.g. payroll base 13,306.67 = $665.33B MOE / 5%) are noted in the remark column."),
        ("Legend", "Blue font = hard-coded input (ledger value or repo value). Black = formula. Green = cross-sheet link."),
        ("Caveat", "Ledger rows marked Low or Med confidence are derived or secondary-sourced; see each row's notes. cbo.gov, jct.gov and ssa.gov blocked automated access, so some CBO figures are via the US-CBO/cbo-data repository or archived copies."),
        ("Bill round 3", "Policy parameters are not ledger data and live on HTF_Model Inputs (constants block): payer 10.58/17.25/21.25/25.25%, "
                         "individual 0/8/9.5/12/15%, $20B non-repayable startup grant (§7(f)(2)), reserve floor 0.4 month PY2-6 / 0.75 PY7 / 1.0 PY8+. "
                         "No new sourced figures were needed for round 3."),
        ("Bill round 5", "Designated Chronic Condition co-pay exemption from PY3 (dcc_share 10%, 5-20%): UNSOURCED analyst estimate; no ledger row anchors it "
                         "(nearest public figure, MEPS Stat Brief 568: out-of-pocket = 6.2% of diabetes treatment spending, is context only)."),
        ("Bill round 4", "Retiree rate 6% up to $100k; MOE floor 100/90/75/50/25/0% PY2-PY7+; self-employed/contractor base excludes own qualified-plan "
                         "contributions, proxied by the W-2 deferral share GAP-SSA-DEFCOMP-2023 / GAP-SSA-BINS-2023 = 4.017% (no SE-specific source in the ledgers)."),
        ("Not here", "Model logic, scenarios and results are in HTF_Model.xlsx."),
    ]
    for i, (k, v) in enumerate(lines, start=4):
        ws.cell(i, 1, k).font = Font(bold=True)
        c = ws.cell(i, 2, v)
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 14
    ws.column_dimensions["B"].width = 120

    # Key_Inputs
    ws = wb.create_sheet("Key_Inputs")
    title(ws, "Key inputs: repo assumption vs sourced value",
          "$ billions unless unit says otherwise. Difference = sourced - repo; % diff = difference / repo. Blank repo = context row.")
    hdr = ["Ledger ID", "Description", "Repo-assumed value", "Sourced value", "Difference", "% diff", "Unit",
           "Period", "Source", "URL", "Table / page", "Vintage", "Confidence", "Repo remark", "Ledger notes"]
    for j, h in enumerate(hdr, 1):
        ws.cell(4, j, h).style = "Hdr"
    r = 5
    for fn, lid, repo, remark in KEY:
        row = index[(fn, lid)]
        v = to_num(row["value"])
        ws.cell(r, 1, lid).style = "Input"
        ws.cell(r, 2, row["description"])
        if repo is not None:
            c = ws.cell(r, 3, repo)
            c.style = "Input"
            c.number_format = "#,##0.0###"
        c = ws.cell(r, 4, v if v is not None else row["value"])
        c.style = "Input"
        c.number_format = "#,##0.0###"
        if repo is not None and v is not None:
            ws.cell(r, 5, f"=D{r}-C{r}").number_format = "#,##0.0###"
            ws.cell(r, 6, f'=IF(C{r}=0,"n/a",E{r}/C{r})').number_format = "0.0%"
        for j, k in enumerate(["unit", "period", "source_name", "source_url", "table_or_page", "vintage", "confidence"], 7):
            ws.cell(r, j, row[k])
        ws.cell(r, 14, remark)
        ws.cell(r, 15, row["notes"])
        r += 1
    widths = [22, 46, 12, 12, 11, 9, 14, 18, 30, 34, 28, 22, 10, 44, 60]
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    for row in ws.iter_rows(min_row=5, max_row=r - 1):
        for c in row:
            if c.column in (2, 9, 11, 12, 14, 15):
                c.alignment = Alignment(wrap_text=True, vertical="top")
            else:
                c.alignment = Alignment(vertical="top")
    ws.freeze_panes = "C5"
    ws.auto_filter.ref = f"A4:O{r - 1}"

    # Ledgers verbatim
    unver = []
    for sheet, fn in LEDGERS:
        ws = wb.create_sheet(sheet)
        title(ws, f"Ledger: {fn} (verbatim)", "Units per row in the 'unit' column. 'value' converted to a number where numeric; ranges/dates kept as text.")
        for j, h in enumerate(COLS, 1):
            ws.cell(4, j, h).style = "Hdr"
            ws.column_dimensions[get_column_letter(j)].width = WIDTHS[h]
        for i, row in enumerate(data[fn], start=5):
            for j, h in enumerate(COLS, 1):
                val = row[h]
                if h == "value":
                    n = to_num(val)
                    val = n if n is not None else val
                c = ws.cell(i, j, val)
                if h == "value":
                    c.style = "Input"
                    c.number_format = "General"
                if h in ("description", "notes", "source_name", "table_or_page", "vintage"):
                    c.alignment = Alignment(wrap_text=True, vertical="top")
            if row["confidence"] == "UNVERIFIED" or row["value"].strip() == "":
                unver.append((sheet, row))
        ws.freeze_panes = "B5"
        ws.auto_filter.ref = f"A4:M{len(data[fn]) + 4}"

    ws = wb.create_sheet("Unverified")
    title(ws, "UNVERIFIED or empty ledger rows", "Values intentionally left empty - never back-filled. 'Model impact' says what each would have fed.")
    hdr = ["Ledger sheet", "ID", "Description", "Unit", "Period", "Source", "Confidence", "Ledger notes", "Model impact / what it blocks"]
    for j, h in enumerate(hdr, 1):
        ws.cell(4, j, h).style = "Hdr"
    for i, (sheet, row) in enumerate(unver, start=5):
        vals = [sheet, row["id"], row["description"], row["unit"], row["period"], row["source_name"],
                row["confidence"], row["notes"], BLOCKS.get(row["id"], "Not used in the model.")]
        for j, v in enumerate(vals, 1):
            c = ws.cell(i, j, v)
            c.alignment = Alignment(wrap_text=True, vertical="top")
    for j, w in enumerate([18, 22, 44, 12, 16, 30, 12, 50, 60], 1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = "C5"
    ws.auto_filter.ref = f"A4:I{len(unver) + 4}"

    # Ledger notes such as "=pr-28 x (1 - 1/1.8)" are text, not formulas: force string type.
    # The only real formulas are Key_Inputs columns E:F.
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith("=") and not (ws.title == "Key_Inputs" and c.column in (5, 6)):
                    c.data_type = "s"

    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print(f"wrote {OUT}: {len(KEY)} key inputs, {len(unver)} unverified rows")


if __name__ == "__main__":
    main()
