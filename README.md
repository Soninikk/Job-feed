# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Run
```
python -m venv .venv && .venv/bin/pip install pytest && .venv/bin/pytest -q
python api/jobs.py   # http://localhost:8000/jobs?city=Pune&q=analyst  (add &all=1 to include non-fresher posts)
```
**Live:** https://job-feed-starter-rust-phi.vercel.app/jobs?city=Pune&q=analyst

See `NOTES.md` for what broke and what changed.
