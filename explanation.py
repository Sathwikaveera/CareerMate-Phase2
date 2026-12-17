"""
CareerMate Phase 2 - Explanation and Proof-Tree Module
Builds readable trees from the inference engine's existing proof trace.
It does not implement or alter the team's inference algorithms or rules.
"""


def _short(value):
    return repr(value)


def build_proof_tree(query, result, proof_trace=None, method="backward"):
    """Build a display tree from an existing engine proof trace."""
    trace = list(proof_trace or [])
    root = {
        "label": f"QUERY: {_short(query)}",
        "status": "PROVED" if result else "NOT PROVED",
        "children": []
    }

    if not result:
        root["children"].append({
            "label": "No matching known fact or applicable rule could prove this query.",
            "status": "failed",
            "children": []
        })
        return root

    fact_steps = [step for step in trace if step.get("type") == "fact"]
    rule_steps = [step for step in trace if step.get("type") == "rule"]

    def apply_substitution(value, substitutions):
        if isinstance(value, str) and value.startswith("?"):
            return substitutions.get(value, value)
        if isinstance(value, tuple):
            return tuple(apply_substitution(item, substitutions) for item in value)
        if isinstance(value, list):
            return [apply_substitution(item, substitutions) for item in value]
        return value

    if rule_steps:
        last_rule = rule_steps[-1]
        rule = last_rule.get("rule", {})
        conditions = rule.get("conditions", [])
        rule_node = {
            "label": "RULE APPLIED: " + _short(rule.get("conclusion", query)),
            "status": "proved",
            "substitution": last_rule.get("substitution", {}),
            "children": []
        }
        substitutions = last_rule.get("substitution", {})
        for condition in conditions:
            grounded_condition = apply_substitution(condition, substitutions)
            matched = None
            for step in fact_steps:
                if step.get("goal") == grounded_condition or step.get("fact") == grounded_condition:
                    matched = step
                    break
            if matched is not None:
                fact_value = matched.get("fact", matched.get("goal", grounded_condition))
                label = "FACT: " + _short(fact_value)
            else:
                # Forward chaining records rule applications, not each matched premise.
                label = "PREMISE SATISFIED: " + _short(grounded_condition)
            rule_node["children"].append({
                "label": label,
                "status": "proved",
                "children": []
            })
        root["children"].append(rule_node)
    elif fact_steps:
        for step in fact_steps:
            root["children"].append({
                "label": "MATCHING FACT: " + _short(step.get("fact", step.get("goal"))),
                "status": "proved",
                "children": []
            })
    else:
        root["children"].append({
            "label": "Engine returned YES; no trace entries were supplied.",
            "status": "proved",
            "children": []
        })
    return root


def render_proof_tree(node, prefix="", last=True):
    """Render a tree dictionary as plain text for terminal/API output."""
    connector = "└── " if last else "├── "
    lines = [prefix + connector + node.get("label", "")]
    children = node.get("children", [])
    child_prefix = prefix + ("    " if last else "│   ")
    for index, child in enumerate(children):
        lines.extend(render_proof_tree(child, child_prefix, index == len(children) - 1).splitlines())
    return "\n".join(lines)


def explain_result(query, result, proof_trace=None, substitutions=None, method="backward"):
    proof_trace = proof_trace or []
    substitutions = substitutions or {}
    tree = build_proof_tree(query, bool(result), proof_trace, method)
    if result:
        reason = "The query was supported by the available facts and inference rules."
    else:
        reason = "No proof was found in the current knowledge base; the query is not established."
    return {
        "query": query,
        "result": bool(result),
        "answer": "YES" if result else "NO",
        "method": method,
        "rules_used": proof_trace,
        "substitutions": substitutions,
        "reason": reason,
        "proof_tree": tree,
        "tree_text": render_proof_tree(tree)
    }


def format_explanation(explanation):
    lines = [
        f"Question: {explanation['query']}",
        f"Result: {explanation.get('answer', 'YES' if explanation['result'] else 'NO')}",
        f"Method: {explanation.get('method', 'inference')}",
        f"Reason: {explanation['reason']}",
        "Proof / failure tree:",
        explanation.get("tree_text", "(no tree available)")
    ]
    if explanation.get("substitutions"):
        lines.append("Substitutions:")
        for variable, value in explanation["substitutions"].items():
            lines.append(f"- {variable} = {value}")
    return "\n".join(lines)
