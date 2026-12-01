"""Section 8 helper: (a) HTF co-pays paid by Medicaid enrollees (the offset a §25 carve-out removes), (b) MEPS 2024 spending of
poor uninsured vs Medicaid-covered adults 19-64 (illustrates the per-person cost of the coverage gap). Reuses dcc_meps.py pricing."""
import sys
import numpy as np, pandas as pd
src = open(sys.argv[3]).read().split("rows = []")[0]
exec(src)                                   # builds P, allev, capped_total, base_c
ins = rd(f"{D1}/h256.dta", ["DUPERSID", "MCDEV24", "MCREV24", "UNINS24", "TOTEXP24", "POVLEV24", "AGE24X", "PERWT24F"]).set_index("DUPERSID")
ins = ins.loc[P.index]
mcd = set(ins.index[ins.MCDEV24 == 1])
cp = allev.cp.to_numpy().copy()
cp_mcd = np.where(allev.DUPERSID.isin(mcd), 0, cp)
c0, _ = capped_total(cp); c1, _ = capped_total(cp_mcd)
dual = set(ins.index[(ins.MCDEV24 == 1) & (ins.MCREV24 == 1)])
c2, _ = capped_total(np.where(allev.DUPERSID.isin(mcd - dual), 0, cp))
print(f"co-pays total {c0/1e9:.2f}B; paid by persons with any Medicaid in 2024 {(c0-c1)/1e9:.2f}B ({(c0-c1)/c0:.1%}); excl. duals {(c0-c2)/1e9:.2f}B")
print(f"persons with any Medicaid {ins.PERWT24F[ins.MCDEV24==1].sum()/1e6:.1f}M; duals {ins.PERWT24F[list(dual)].sum()/1e6:.1f}M")
a = ins[(ins.AGE24X.between(19, 64)) & (ins.POVLEV24 < 100)]
for lab, m in (("uninsured all year", a.UNINS24 == 1), ("any Medicaid, no Medicare", (a.MCDEV24 == 1) & (a.MCREV24 != 1))):
    s = a[m]
    print(f"adults 19-64 <100% FPL, {lab}: n={len(s)}, weighted {s.PERWT24F.sum()/1e6:.1f}M, mean TOTEXP24 ${np.average(s.TOTEXP24, weights=s.PERWT24F):,.0f}")
