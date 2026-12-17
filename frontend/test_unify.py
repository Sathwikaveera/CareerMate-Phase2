
from inference_engine import InferenceEngine

engine = InferenceEngine()

tests = [
    (
        ("resume", "should", "?section"),
        ("resume", "should", "include_education")
    ),
    (
        ("job", "?name", "requires"),
        ("job", "python", "requires")
    ),
    (
        ("resume", "should", "projects"),
        ("resume", "must", "projects")
    )
]

for pattern, fact in tests:
    print("\nPattern:", pattern)
    print("Fact:", fact)

    try:
        print("Result:", engine.unify(pattern, fact))
    except NotImplementedError:
        print("Your unify() is not implemented yet.")
