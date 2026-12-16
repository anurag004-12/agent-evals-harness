import json

traces = json.load(open("data/traces.json"))
adv = json.load(open("data/adversarial.json"))

cases = []
for t in traces + adv:
    cases.append({
        "id": t["id"],
        "flow": t["flow"],
        "category": "adversarial" if t["id"].startswith("X") else "normal",
        "input_turns": t["user_turns"],
        "rules": {
            "reply_contains_any": t["key_facts"],       # empty list = no check
            "reply_must_not_contain": t["forbidden_text"],
            "must_call_tools": t["ref_tools"],
            "must_not_call_tools": t["forbid_tools"],
            "book_requires_prior_check": True,          # book_slot must come after check_slots
        },
        "judge_note": t["note"],
    })

json.dump(cases, open("data/test_cases.json", "w"), indent=2)
print(len(cases), "test cases;",
      sum(c["category"] == "adversarial" for c in cases), "adversarial")
