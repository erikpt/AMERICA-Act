# Review

Full review of the AMERICA Act bill text and financial model (see the Claude Doc and GitHub issues for findings).

- `Excel/HTF_Model.xlsx`: the financial model. Scenario D is the closing package the bill is drafted to; Scenario A replicates the repo's original model. Sheet `Checks` must read all PASS.
- `Excel/Sourced_Inputs.xlsx`: every input with its source, or flagged as an analyst assumption.
- `Excel/archive/`: earlier versions of both workbooks (v1 to latest round).
- `build/`: generators. `build_inputs.py`, `build_model.py` (workbooks), `reference_model.py` (independent pure-Python model; `verify.py` diffs it against the workbook), `export_csv.py` and `make_charts.py` (regenerate the `Financial Modeling/` CSVs and PNGs from the workbook).
- `working/`: research notes, sourced input CSVs, the fix log (`fix_log.md`: every finding and open decision) and `public_facts.md` (the numbers public documents must use).
- `working/data/repo_baseline_staff_HTF_2026_2035.csv`: the repo's original staff-scoring CSV (from before the review), kept because the files under `Financial Modeling/` now hold the closing-package results. Scenario A in the workbook ties to this file.

Rebuild order after any bill or input change: `build_inputs.py` then `build_model.py`, recalculate with LibreOffice, run `verify.py`, then `export_csv.py` and `make_charts.py`, then update `working/public_facts.md` and the public documents.
