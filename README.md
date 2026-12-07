# Jobfolio

Jobfolio is the Frontend Track submission for the EventBeep engineering assignment.
The React page lets readers search fictional fresher roles by title or company and filter by city.
`jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into the feed used by the page.

[Live website](https://jobfolio-one.vercel.app/) · [GitHub repository](https://github.com/altafshaikh7/jobfolio)

See `ISSUE.md` for the original assignment. To set up Python and run the tests from the project root on Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install pytest
.\.venv\Scripts\python.exe -m pytest -q
```

If the virtual environment already exists, skip the first command.

## Export the fresher feed

From the project root on Windows, run:

```powershell
.\.venv\Scripts\python.exe scripts/export_feed.py
```

This regenerates `frontend/public/jobs.json` from `data/jobs.json` and prints both record counts.
The first record for each case-insensitive company, title, and source city determines eligibility.
City aliases can therefore produce similar-looking listings after normalization. Eligibility follows
the experience field, so some eligible listings have “Senior” in the title.

## Run the frontend

With Node.js and npm installed, run these commands from the project root:

```powershell
cd frontend
npm ci
npm run dev
```

Open the local URL printed by Vite (normally `http://localhost:5173/`).
Search by title or company and select a city to narrow the fictional listings.
The page reads `public/jobs.json` at runtime and preserves the Python export order.

From `frontend`, run `npm run build` to create `dist/`.
Run `npm test` to check the search and city filter logic.
Run `npm run preview` to check that build locally.
