# AMERICA Act website

Source for [americaact.com](https://americaact.com). The bill, the financial model and the review
work live on the [`main` branch](https://github.com/erikpt/AMERICA-Act/tree/main). This branch holds
only the website and the few files it builds from.

- `website/`: the Astro site. Build with `cd website && npm install && npm run build` (output `website/dist`).
- `brand/`: logo kit and palette source. The site serves copies from `website/public/brand`.
- Copies of files from `main` that pages render at build time: `Bill_Text.md`, `AMERICA_Act_One_Pager.md`,
  `AMERICA_Act_Voter_Handout.md`, `AMERICA_Act_Best_Ideas_OnePager.md`, `Financial Modeling/Financials.md`.
  Edit these on `main`, then refresh them here with
  `git checkout main -- Bill_Text.md AMERICA_Act_One_Pager.md AMERICA_Act_Voter_Handout.md AMERICA_Act_Best_Ideas_OnePager.md "Financial Modeling/Financials.md"`.
- `website/public/downloads/`: PDFs, Excel models and the key-files zip. They are committed because the host
  has no Chrome. Rebuild after the bill or model changes with `BILL_ROOT=<checkout of main> python website/scripts/build_downloads.py`.

Hosting: Cloudflare, root directory `website/`, build command `npm run build`, output `dist`.
