"""
CareerMate Phase 2 - Demonstration and 10-query test runner.
Uses only facts/rules already present in knowledge_base.py.
"""

from inference_engine import InferenceEngine
from explanation import explain_result, format_explanation


DEMO_QUERIES = [
    {
        "id": 1,
        "name": "Known fact: Python skill",
        "query": ("knows", "Sath", "Python"),
        "expected": True,
        "category": "fact"
    },
    {
        "id": 2,
        "name": "Known fact: Java skill",
        "query": ("knows", "Sath", "Java"),
        "expected": True,
        "category": "fact"
    },
    {
        "id": 3,
        "name": "Known fact: SQL skill",
        "query": ("knows", "Sath", "SQL"),
        "expected": True,
        "category": "fact"
    },
    {
        "id": 4,
        "name": "Rule-derived: software developer eligibility",
        "query": ("eligible", "Sath", "Software Developer"),
        "expected": True,
        "category": "rule"
    },
    {
        "id": 5,
        "name": "Known fact: C++ skill",
        "query": ("knows", "Sath", "C++"),
        "expected": True,
        "category": "fact"
    },
    {
        "id": 6,
        "name": "Negative: unsupported data scientist eligibility",
        "query": ("eligible", "Sath", "Data Scientist"),
        "expected": False,
        "category": "negative"
    },
    {
        "id": 7,
        "name": "Negative: unknown person's Python skill",
        "query": ("knows", "Alex", "Python"),
        "expected": False,
        "category": "missing information"
    },
    {
        "id": 8,
        "name": "Negative: unknown person's developer eligibility",
        "query": ("eligible", "Alex", "Software Developer"),
        "expected": False,
        "category": "missing information"
    },
    {
        "id": 9,
        "name": "Negative: unsupported JavaScript skill",
        "query": ("knows", "Sath", "JavaScript"),
        "expected": False,
        "category": "negative"
    },
    {
        "id": 10,
        "name": "Negative: unsupported software engineer role",
        "query": ("eligible", "Sath", "Software Engineer"),
        "expected": False,
        "category": "negative"
    }
]


def run_one(item, method="backward"):
    engine = InferenceEngine()
    query = item["query"]

    if method == "forward":
        result = engine.forward_chain(query)
    else:
        result = engine.backward_chain(query)

    trace = list(engine.proof_trace)

    if result and query in engine.facts:
        trace = [{
            "type": "fact",
            "goal": query,
            "fact": query
        }]

    explanation = explain_result(
        query=query,
        result=result,
        proof_trace=trace,
        method=method
    )

    return {
        "id": item["id"],
        "name": item["name"],
        "query": query,
        "expected": item["expected"],
        "result": bool(result),
        "passed": bool(result) == item["expected"],
        "category": item["category"],
        "proof_trace": engine.proof_trace,
        "explanation": explanation
    }


def run_all_tests():
    results = []

    for item in DEMO_QUERIES:
        forward = run_one(item, "forward")
        backward = run_one(item, "backward")

        results.append({
            "id": item["id"],
            "name": item["name"],
            "query": item["query"],
            "expected": item["expected"],
            "forward_result": forward["result"],
            "backward_result": backward["result"],
            "forward_passed": forward["passed"],
            "backward_passed": backward["passed"],
            "forward_tree": forward["explanation"]["proof_tree"],
            "backward_tree": backward["explanation"]["proof_tree"],
            "forward_tree_text": forward["explanation"]["tree_text"],
            "backward_tree_text": backward["explanation"]["tree_text"],
            "category": item["category"]
        })

    return results


def print_demo():
    print("=" * 72)
    print("CAREERMATE PHASE 2 - THREE QUERY DEMONSTRATION")
    print("=" * 72)

    selected = [
        DEMO_QUERIES[0],
        DEMO_QUERIES[3],
        DEMO_QUERIES[5]
    ]

    for item in selected:
        print(f"\nDEMO {item['id']}: {item['name']}")

        for method in ("forward", "backward"):
            result = run_one(item, method)

            status = "YES" if result["result"] else "NO"
            print(f"\n{method.upper()} CHAINING: {status}")
            print(format_explanation(result["explanation"]))

    print("\n" + "=" * 72)
    print("TEN-QUERY COMPARISON")
    print("=" * 72)

    results = run_all_tests()

    print(f"{'#':<3} {'Query':<49} {'FC':<5} {'BC':<5}")
    print("-" * 72)

    for row in results:
        print(
            f"{row['id']:<3} "
            f"{row['name'][:48]:<49} "
            f"{str(row['forward_result']):<5} "
            f"{str(row['backward_result']):<5}"
        )

    fc_pass = sum(row["forward_passed"] for row in results)
    bc_pass = sum(row["backward_passed"] for row in results)

    print(f"\nForward chaining: {fc_pass}/10 expected outcomes matched")
    print(f"Backward chaining: {bc_pass}/10 expected outcomes matched")

    return results


if __name__ == "__main__":
    print_demo()