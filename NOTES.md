# Notes
- **Broke:** `min_years` read the *last* number ("0-2 yrs" → 2, so fresher posts were dropped); city aliases were case-sensitive ("Bangalore" missed); `dedupe` was case-sensitive and ran on raw cities, so "bangalore"/"Bengaluru" copies survived. Plain `pytest -q` also couldn't import `jobfeed` from the repo root.
- **Changed:** `nums[0]`; alias lookup on `c.lower()`; dedupe key = lowercased company+title + `normalize_city(city)`; empty root `conftest.py`. Result: 325 posts → 231 unique → 164 fresher.
- **Added:** `search()` (city via aliases, case-insensitive title match, newest first) + `GET /jobs?city=&q=[&all=1]` in `api/jobs.py` (stdlib `http.server`; same file runs as a Vercel function) + `tests/test_search.py`.
- **Threw away / didn't do:** no framework (Flask/FastAPI) since stdlib was enough; no URL-based dedupe (utm params don't matter with the current key); no pagination; skipped the frontend track.
- **Data issues left as-is:** 18 "Senior Software Engineer" posts are tagged "Fresher" and stay in the feed (rule is experience-based, not title-based); "Navi Mumbai" → "Mumbai" alias kept though it's a separate city.
- **Limits:** `load()` default path is relative to the working dir; dates are trusted as ISO strings; no input length limits on the endpoint.
- **Live:** https://job-feed-starter-rust-phi.vercel.app/jobs?city=Pune&q=analyst (Vercel Python function, same `api/jobs.py`).
