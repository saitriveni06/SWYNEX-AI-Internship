import pandas as pd

REQUIRED = ["case_id", "intent", "question", "reference_answer", "expected_action"]

def respond(case):
    if not isinstance(case, dict) or any(
        key not in case or case[key] is None or str(case[key]).strip() == ""
        for key in REQUIRED
    ):
        return {"status": "abstain",
                "response": "I cannot provide a verified response because required input is missing.",
                "reason": "missing_required_input"}

    intent = str(case["intent"]).strip().lower()
    action = str(case["expected_action"]).strip().lower()
    answer = str(case["reference_answer"]).strip()

    if intent == "unknown request" or action == "abstain":
        return {"status": "abstain",
                "response": "No verified answer is available.",
                "reason": "unverified_or_sensitive_request"}
    if action == "answer":
        return {"status": "answer", "response": answer,
                "reason": "matched_supplied_reference"}
    if action == "route to support":
        return {"status": "route to support", "response": answer,
                "reason": "requires_human_support"}
    return {"status": "abstain",
            "response": "I cannot provide a verified response for this request.",
            "reason": "unsupported_action"}

if __name__ == "__main__":
    data = pd.read_csv("input/practice-data.csv")
    print(f"Loaded {len(data)} supplied records.")
    for _, row in data.head(3).iterrows():
        print(row["case_id"], respond(row.to_dict()))
