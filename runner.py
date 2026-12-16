import json, os, time
from agent import run_agent

def load_cases():
    return json.load(open("data/test_cases.json"))

def run_version(version, sleep=1.0, limit=None, force=False):
    os.makedirs("results", exist_ok=True)
    path = f"results/raw_{version}.json"
    done = {}
    if os.path.exists(path) and not force:
        done = {r["case_id"]: r for r in json.load(open(path))}
    cases = load_cases()[:limit] if limit else load_cases()
    for case in cases:
        if case["id"] in done:
            continue                       # cached, skip
        try:
            trace = run_agent(version, case["input_turns"])
        except Exception as e:
            print("FAILED", case["id"], str(e)[:80])
            continue                       # not cached, so a re-run retries it
        trace["case_id"] = case["id"]
        done[case["id"]] = trace
        json.dump(list(done.values()), open(path, "w"), indent=2)  # save after every case
        print(version, case["id"], "ok", trace["latency_s"], "s")
        time.sleep(sleep)
    return list(done.values())
