"""Recalculate both workbooks in LibreOffice, then verify them.

1. reference_model.py vs recalculated Engine values, every scenario, every year
   (inflows, outlays, balance, cumulative, reserve months); max |diff| must be < 0.01.
2. Scan every sheet for error values.
3. Repo_Replica ties to the repo CSV (2026 balance 61.5; 2035 cumulative 5,139.6).
4. Formula vs hard-coded cell counts per sheet.
5. Cached values present for every formula cell; formulas retained; chart present; Checks all PASS.
Usage: python verify.py   (run build_inputs.py and build_model.py first)
"""
import csv
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).parent))
import reference_model as ref  # noqa: E402  (independent implementation)

ROOT = Path(__file__).resolve().parents[2]
XL = ROOT / "Review" / "Excel"
SOFFICE = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
ERRORS = ("#REF!", "#DIV/0!", "#NAME?", "#VALUE!", "#N/A", "#NUM!", "#NULL!", "Err:")


def recalc(src, dst):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run([SOFFICE, "--headless", "--calc", "--convert-to", "xlsx", "--outdir", td, str(src)],
                       check=True, capture_output=True)
        shutil.move(str(Path(td) / src.name), dst)


def main():
    ok = True
    recalc(XL / "HTF_Model_raw.xlsx", XL / "HTF_Model.xlsx")
    (XL / "HTF_Model_raw.xlsx").unlink()
    tmp = XL / "Sourced_Inputs_raw.xlsx"
    shutil.move(XL / "Sourced_Inputs.xlsx", tmp)
    recalc(tmp, XL / "Sourced_Inputs.xlsx")
    tmp.unlink()

    for name in ("HTF_Model.xlsx", "Sourced_Inputs.xlsx"):
        path = XL / name
        wv = load_workbook(path, data_only=True)
        wf = load_workbook(path)
        print(f"\n=== {name}")
        # (2) errors, (4) counts, (5) cached values
        print(f"{'sheet':16s} {'formulas':>9s} {'numbers':>8s} {'text':>6s} {'no-cache':>8s} {'errors':>6s}")
        for ws in wf.worksheets:
            wsv = wv[ws.title]
            nf = nn = nt = nocache = nerr = 0
            for row in ws.iter_rows():
                for c in row:
                    if c.value is None:
                        continue
                    cached = wsv[c.coordinate].value
                    if c.data_type == "f":
                        nf += 1
                        if cached is None:
                            nocache += 1
                    elif isinstance(c.value, (int, float)):
                        nn += 1
                    else:
                        nt += 1
                    if isinstance(cached, str) and cached.startswith(ERRORS):
                        nerr += 1
            print(f"{ws.title:16s} {nf:9d} {nn:8d} {nt:6d} {nocache:8d} {nerr:6d}")
            ok &= nerr == 0 and nocache == 0

    wv = load_workbook(XL / "HTF_Model.xlsx", data_only=True)
    wf = load_workbook(XL / "HTF_Model.xlsx")
    eng = wv["Engine"]
    rows = {eng.cell(r, 1).value: r for r in range(1, eng.max_row + 1) if eng.cell(r, 1).value}
    # (1) reference vs workbook
    out = ref.scenarios()
    worst = (0.0, None)
    for sid, res in out.items():
        for k in ("IN", "OUT", "bal", "cum", "mon"):
            r = rows[f"{sid}.{k}"]
            for i in range(10):
                d = abs(eng.cell(r, 3 + i).value - res[k][i])
                if d > worst[0]:
                    worst = (d, f"{sid}.{k} {2026 + i}")
    print(f"\n(1) reference_model vs Engine: {len(out)} scenarios x 5 series x 10 years; max |diff| = {worst[0]:.3e} ({worst[1]})")
    ok &= worst[0] < 0.01

    # (1b) flag-by-flag effect test: every bridge flag must move the result (forward or reverse order),
    # except step 20, whose central treatment (carve-outs inside the outlay cap) adds $0 by construction.
    br = wv["Bridge"]
    print("\n(1b) flag-by-flag effects (workbook | reference), $B")
    print(f"{'step':>4s} {'fwd 2026':>10s} {'fwd 10yr':>10s} {'rev 2026':>10s} {'rev 10yr':>10s}  ref-diff  moves?")
    for k in range(1, ref.NG + 1):
        r = 5 + k
        wb_vals = [br.cell(r, c).value for c in (5, 8, 10, 11)]
        lo_rev = f"R{k + 1:02d}" if k < ref.NG else "A"
        rf = [out[f"S{k:02d}"]["bal"][0] - out[f"S{k - 1:02d}"]["bal"][0], out[f"S{k:02d}"]["cum"][-1] - out[f"S{k - 1:02d}"]["cum"][-1],
              out[f"R{k:02d}"]["bal"][0] - out[lo_rev]["bal"][0], out[f"R{k:02d}"]["cum"][-1] - out[lo_rev]["cum"][-1]]
        d = max(abs(a - b) for a, b in zip(wb_vals, rf))
        moves = any(abs(x) > 1e-6 for x in wb_vals)
        expect = k != 20
        print(f"{k:4d} {wb_vals[0]:10.1f} {wb_vals[1]:10.1f} {wb_vals[2]:10.1f} {wb_vals[3]:10.1f}  {d:.1e}  {'yes' if moves else 'no (by design)' if not expect else 'NO'}")
        ok &= d < 0.01 and (moves == expect)

    # (1c) Policy_Levers break-even: workbook linear approximation vs exact bisection in the reference model
    pl = wv["Policy_Levers"]
    r0 = next(r for r in range(1, pl.max_row + 1) if str(pl.cell(r, 1).value).startswith("Ten-year cumulative balance = 0"))
    print("\n(1c) break-even payer uplift (pts): workbook linear | reference exact")
    for i, tgt in enumerate(("cum", "res0", "res1")):
        print(f"    {tgt:5s} {pl.cell(r0 + i, 3).value:8.3f} | {ref.breakeven(tgt):8.3f}")

    # (3) tie-out to repo CSV, read independently of the workbook's own checks
    with open(ROOT / "Review" / "working" / "data" / "repo_baseline_staff_HTF_2026_2035.csv") as f:   # git HEAD snapshot
        csvrows = list(csv.DictReader(f))
    rr = wv["Repo_Replica"]
    lab = {rr.cell(r, 1).value: r for r in range(1, rr.max_row + 1) if rr.cell(r, 1).value}
    bal26, cum35 = rr.cell(lab["Balance"], 3).value, rr.cell(lab["Cumulative"], 12).value
    mx = 0.0
    for name, col in (("Inflows", "Inflows_B"), ("Outlays", "Outlays_B"), ("Balance", "Balance_B"), ("Cumulative", "Cumulative_B")):
        for i in range(10):
            mx = max(mx, abs(rr.cell(lab[name], 3 + i).value - float(csvrows[i][col])))
    eA = abs(eng.cell(rows["A.bal"], 3).value - bal26)
    print(f"(3) Repo_Replica 2026 balance = {bal26:.3f} (repo 61.5); 2035 cumulative = {cum35:.3f} (repo 5,139.648); "
          f"max |replica - CSV| (inflows/outlays/balance/cumulative) = {mx:.4f}; Engine A vs replica 2026 = {eA:.2e}")
    ok &= abs(round(bal26, 1) - 61.5) < 1e-9 and abs(cum35 - 5139.648) <= 0.5 and mx <= 0.5

    # (5) workbook Checks sheet, formulas retained, chart present
    ch = wv["Checks"]
    results = [ch.cell(r, 5).value for r in range(5, ch.max_row + 1) if ch.cell(r, 1).value is not None]
    npass = sum(1 for x in results if x == "PASS")
    print(f"(5) Checks sheet: {npass}/{len(results)} PASS; overall = {ch.cell(ch.max_row, 5).value}")
    ok &= npass == len(results)
    sample = wf["Engine"].cell(rows["C.bal"], 3).value
    print(f"    formula retained, Engine C.bal 2026: {sample}")
    print(f"    charts on Bridge after recalc: {len(wf['Bridge']._charts)}")
    ok &= isinstance(sample, str) and sample.startswith("=") and len(wf["Bridge"]._charts) == 1
    print("\nOVERALL:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
