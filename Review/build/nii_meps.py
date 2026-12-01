"""Section 9 proxy: who holds investment income, by age (MEPS 2024 HC-256 person income). MEPS under-reports and top-codes
investment income, so this understates the top and overstates the share of retirees and of lower-income households.
Usage: python -I nii_meps.py <dir with h256.dta>"""
import sys
import numpy as np
import pandas as pd
c = ["PERWT24F", "AGE24X", "FAMINC24", "INTRP24X", "DIVDP24X", "SALEP24X", "TRSTP24X", "SSECP24X", "PENSP24X", "IRASP24X"]
f = pd.read_stata(f"{sys.argv[1]}/h256.dta", columns=c, convert_categoricals=False)
f = f[f.PERWT24F > 0]
f["nii"] = f[["INTRP24X", "DIVDP24X", "SALEP24X", "TRSTP24X"]].clip(lower=0).sum(axis=1)
w = f.PERWT24F * f.nii
T = w.sum()
print(f"MEPS NII proxy total ${T/1e9:.0f}B (SOI TY2023 comparable items are far larger: MEPS under-reports)")
for lab, m in [("age 65+", f.AGE24X >= 65), ("receives Social Security", f.SSECP24X > 0),
               ("age 65+ or receives SS/pension/IRA", (f.AGE24X >= 65) | (f.SSECP24X > 0) | (f.PENSP24X > 0) | (f.IRASP24X > 0)),
               ("family income < $200k", f.FAMINC24 < 200000), ("age 65+ AND family income < $200k", (f.AGE24X >= 65) & (f.FAMINC24 < 200000))]:
    print(f"share of NII proxy held by {lab}: {w[m].sum()/T:.1%}")
