from jobfeed.feed import load, search, fresher_feed

JOBS = load()

def test_search_city_alias_and_query():
    r = search(JOBS, city="bangalore", role_contains="ANALYST")
    assert r and all(j["city"] == "Bengaluru" and "analyst" in j["title"].lower() for j in r)

def test_search_newest_first_and_fresher_only():
    r = search(JOBS)
    assert [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)
    assert len(r) == len(fresher_feed(JOBS)) < len(search(JOBS, fresher_only=False))

def test_feed_has_no_cross_alias_duplicates():
    keys = [(j["company"].lower(), j["title"].lower(), j["city"]) for j in fresher_feed(JOBS)]
    assert len(keys) == len(set(keys))
