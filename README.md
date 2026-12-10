# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. The 3 original failures are fixed (see `NOTES.md`); task in `ISSUE.md`.

## Run
```
python -m venv .venv && .venv/bin/pip install pytest && .venv/bin/pytest -q
python api/jobs.py   # http://localhost:8000/jobs?city=Pune&q=analyst  (add &all=1 to include non-fresher posts)
```
## API: `GET /jobs`
Params: `city` (any spelling/alias, e.g. `bangalore`, `PUNE`), `q` (title contains, case-insensitive), `all=1` (include non-fresher posts). Returns `{"count": N, "jobs": [...]}`, newest first.

| Request | Live | Result |
|---|---|---|
| City + search | https://job-feed-starter-rust-phi.vercel.app/jobs?city=Pune&q=analyst | 1 job |
| City alias | https://job-feed-starter-rust-phi.vercel.app/jobs?city=bangalore | 23 jobs, shown as Bengaluru |
| Search only | https://job-feed-starter-rust-phi.vercel.app/jobs?q=intern | 55 jobs (interns, all cities) |
| Full fresher feed | https://job-feed-starter-rust-phi.vercel.app/jobs | 164 jobs |
| All posts (deduped) | https://job-feed-starter-rust-phi.vercel.app/jobs?all=1 | 231 jobs |
| All posts in a city | https://job-feed-starter-rust-phi.vercel.app/jobs?city=Pune&all=1 | 38 jobs (fresher + experienced) |
| Unknown path | https://job-feed-starter-rust-phi.vercel.app/nope | 404 |

Locally, replace `https://job-feed-starter-rust-phi.vercel.app` with `http://localhost:8000`.

See `NOTES.md` for what broke and what changed.
