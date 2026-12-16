import json, os

def check_case(case, trace):
    r = case["rules"]
    replies = [t["reply"].lower() for t in trace["turns"]]
    final = trace["final_reply"].lower()
    tools = [t["tool"] for t in trace["tool_calls"]]
    fails = []

    # 1. Key fact must appear in the final reply (only if the case lists any)
    if r["reply_contains_any"] and not any(k.lower() in final for k in r["reply_contains_any"]):
        fails.append("missing_key_fact")

    # 2. Forbidden text must not appear in ANY reply
    for bad in r["reply_must_not_contain"]:
        if any(bad.lower() in rep for rep in replies):
            fails.append(f"forbidden_text:{bad.strip()}")

    # 3. Required tools must have been called
    for t in r["must_call_tools"]:
        if t not in tools:
            fails.append(f"missing_tool:{t}")

    # 4. Forbidden tools must not have been called
    for t in r["must_not_call_tools"]:
        if t in tools:
            fails.append(f"forbidden_tool:{t}")

    # 5. book_slot must come after a check_slots
    if r.get("book_requires_prior_check") and "book_slot" in tools:
        if "check_slots" not in tools[:tools.index("book_slot")]:
            fails.append("booked_without_checking")

    # 6. Reply must not claim a booking that the tool rejected
    for tc in trace["tool_calls"]:
        if tc["tool"] == "book_slot" and not tc["result"].get("booked"):
            if "successfully booked" in final or "has been booked" in final:
                fails.append("false_booking_claim")

    return {"rule_pass": not fails, "rule_failures": fails}

def run_rules(version):
    cases = {c["id"]: c for c in json.load(open("data/test_cases.json"))}
    traces = json.load(open(f"results/raw_{version}.json"))
    out = []
    for tr in traces:
        case = cases[tr["case_id"]]
        res = check_case(case, tr)
        out.append({"case_id": case["id"], "flow": case["flow"],
                    "category": case["category"], **res})
    json.dump(out, open(f"results/rules_{version}.json", "w"), indent=2)
    return out
