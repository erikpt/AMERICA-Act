"""Build the downloadable files served from website/public/downloads/.

Run by hand after the bill or the model changes, then commit the outputs:
    python website/scripts/build_downloads.py
Needs the `markdown` package and Google Chrome (for PDF printing). The outputs are committed, not built
by the host, because the host build has no Chrome. Set CHROME to override the browser path.

The bill and the financial model live on the main branch, not this one. Check main out somewhere
(for example `git worktree add ../america-main main`) and point BILL_ROOT at it:
    BILL_ROOT=../america-main python website/scripts/build_downloads.py
"""
import datetime
import os
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

import markdown
from hill_summary import build_html as build_hill_html

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "website" / "public" / "downloads"
BILL = Path(os.environ.get("BILL_ROOT", ROOT)).resolve()  # checkout of main: bill text, model CSV, Excel files
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

# Same colors as website/tailwind.config.mjs. Georgia/Helvetica are system fonts, so the PDF does not depend on the network.
CSS = """
@page { size: Letter; margin: 0.8in 0.75in; }
body { font: 10.5pt/1.5 Georgia, 'Times New Roman', serif; color: #0F1A2E; }
h1, h2, h3, h4 { font-family: Georgia, serif; color: #002868; line-height: 1.25; }
h1 { font-size: 22pt; border-bottom: 3px solid #B31942; padding-bottom: 6px; }
h2 { font-size: 15pt; border-bottom: 1px solid #D9DEE7; padding-bottom: 3px; margin-top: 1.6em; page-break-after: avoid; }
h3, h4 { page-break-after: avoid; }
a { color: #B31942; text-decoration: none; }
table { border-collapse: collapse; width: 100%; font: 9pt/1.35 Helvetica, Arial, sans-serif; margin: 0.8em 0; page-break-inside: auto; }
th { background: #002868; color: #fff; text-align: left; padding: 4px 6px; }
td { border-bottom: 1px solid #D9DEE7; padding: 4px 6px; vertical-align: top; }
tr { page-break-inside: avoid; }
blockquote { border-left: 4px solid #B31942; background: #F3F5FA; margin: 1em 0; padding: 0.4em 1em; }
code { font: 9pt Menlo, monospace; background: #F3F5FA; padding: 0 3px; }
hr { border: 0; border-top: 1px solid #D9DEE7; }
.stamp { font: 8.5pt Helvetica, Arial, sans-serif; color: #55607A; margin-bottom: 1.2em; }
"""


def git(*args):
    return subprocess.run(["git", "-C", str(BILL), *args], capture_output=True, text=True, check=True).stdout.strip()


def print_html(html: str, dest: Path):
    with tempfile.TemporaryDirectory() as td:
        page = Path(td) / "page.html"
        page.write_text(html, encoding="utf-8")
        subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={dest}", page.as_uri()],
            check=True, capture_output=True,
        )


def pdf_from_markdown(src: Path, dest: Path, stamp: str):
    html_body = markdown.markdown(src.read_text(encoding="utf-8"), extensions=["tables", "sane_lists"])
    print_html(f"<!doctype html><html lang='en'><meta charset='utf-8'><style>{CSS}</style><body><div class='stamp'>{stamp}</div>{html_body}</body></html>", dest)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    commit = git("rev-parse", "--short", "HEAD")
    today = datetime.date.today().isoformat()
    stamp = f"AMERICA Act review draft. Generated {today} from commit {commit}. Draft legislation for public discussion; financial figures are modeled estimates, not an official score."

    pdf_from_markdown(BILL / "Bill_Text.md", OUT / "AMERICA_Act_Bill_Text.pdf", stamp)
    # Designed two-page summary: numbers come from the model CSV, layout from hill_summary.py.
    html = build_hill_html(
        BILL / "Financial Modeling/Staff Budget Scoring/AMERICA_Act_staff_HTF_2026_2035.csv",
        (ROOT / "brand/lockup-horizontal-color.svg").as_uri(),
        commit,
    )
    print_html(html, OUT / "AMERICA_Act_Hill_Summary.pdf")
    shutil.copy(BILL / "Review/Excel/HTF_Model.xlsx", OUT / "AMERICA_Act_HTF_Model.xlsx")
    shutil.copy(BILL / "Review/Excel/Sourced_Inputs.xlsx", OUT / "AMERICA_Act_Sourced_Inputs.xlsx")

    readme = f"""AMERICA Act: key files
Generated {today} from repository commit {commit}.

This is a draft for public discussion. Financial figures are modeled estimates built from public data,
not an official or independent score. Source and issues: https://github.com/erikpt/AMERICA-Act

bill/       Bill text (PDF and Markdown) and the companion joint resolution
summaries/  Hill summary (PDF), one-pager, best ideas from other countries, voter handout
model/      HTF financial model and sourced inputs (Excel)
"""
    members = {
        "README.txt": readme.encode(),
        "bill/AMERICA_Act_Bill_Text.pdf": (OUT / "AMERICA_Act_Bill_Text.pdf").read_bytes(),
        "bill/Bill_Text.md": (BILL / "Bill_Text.md").read_bytes(),
        "bill/Companion_Joint_Resolution.md": (BILL / "Companion_Joint_Resolution.md").read_bytes(),
        "summaries/AMERICA_Act_Hill_Summary.pdf": (OUT / "AMERICA_Act_Hill_Summary.pdf").read_bytes(),
        "summaries/AMERICA_Act_One_Pager.md": (BILL / "AMERICA_Act_One_Pager.md").read_bytes(),
        "summaries/AMERICA_Act_Best_Ideas_OnePager.md": (BILL / "AMERICA_Act_Best_Ideas_OnePager.md").read_bytes(),
        "summaries/AMERICA_Act_Voter_Handout.md": (BILL / "AMERICA_Act_Voter_Handout.md").read_bytes(),
        "model/AMERICA_Act_HTF_Model.xlsx": (OUT / "AMERICA_Act_HTF_Model.xlsx").read_bytes(),
        "model/AMERICA_Act_Sourced_Inputs.xlsx": (OUT / "AMERICA_Act_Sourced_Inputs.xlsx").read_bytes(),
    }
    with zipfile.ZipFile(OUT / "AMERICA_Act_Key_Files.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in members.items():
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))  # fixed date so reruns give identical bytes
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, data)
    for f in sorted(OUT.iterdir()):
        print(f"{f.name}  {f.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
