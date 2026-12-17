
from knowledge_base import get_facts, get_rules


class InferenceEngine:

    def __init__(self):
        self.facts = get_facts()
        self.rules = get_rules()
        self.proof_trace = []

    # UNIFICATION
    def unify(self, pattern, fact, substitutions=None):

        if substitutions is None:
            substitutions = {}

        if isinstance(pattern, str) and pattern.startswith("?"):
            if pattern in substitutions:
                return self.unify(
                    substitutions[pattern], fact, substitutions
                )

            substitutions[pattern] = fact
            return substitutions

        if isinstance(pattern, (tuple, list)) and isinstance(fact, (tuple, list)):
            if len(pattern) != len(fact):
                return None

            for p, f in zip(pattern, fact):
                substitutions = self.unify(p, f, substitutions)
                if substitutions is None:
                    return None

            return substitutions

        if pattern == fact:
            return substitutions

        return None

    # SUBSTITUTE VARIABLES
    def substitute(self, expression, substitutions):

        if isinstance(expression, str) and expression.startswith("?"):
            value = substitutions.get(expression, expression)

            if value != expression:
                return self.substitute(value, substitutions)

            return value

        if isinstance(expression, tuple):
            return tuple(self.substitute(x, substitutions) for x in expression)

        if isinstance(expression, list):
            return [self.substitute(x, substitutions) for x in expression]

        return expression

    # FORWARD CHAINING
    def forward_chain(self, query=None):

        self.proof_trace = []
        known_facts = list(self.facts)

        changed = True

        while changed:
            changed = False

            for rule in self.rules:
                substitutions_list = [{}]

                for condition in rule["conditions"]:
                    new_list = []

                    for sub in substitutions_list:
                        for fact in known_facts:
                            result = self.unify(condition, fact, sub.copy())

                            if result is not None:
                                new_list.append(result)

                    substitutions_list = new_list

                    if not substitutions_list:
                        break

                for sub in substitutions_list:
                    new_fact = self.substitute(rule["conclusion"], sub)

                    if new_fact not in known_facts:
                        known_facts.append(new_fact)
                        changed = True

                        self.proof_trace.append({
                            "type": "rule",
                            "rule": rule,
                            "conclusion": new_fact,
                            "substitution": sub
                        })

        if query is None:
            return known_facts

        return any(self.unify(query, fact) is not None
                   for fact in known_facts)

    # BACKWARD CHAINING
    def backward_chain(self, query):

        self.proof_trace = []

        def prove(goal, substitutions=None, depth=0, visited=None):

            if substitutions is None:
                substitutions = {}

            if visited is None:
                visited = set()

            if depth > 50:
                return False

            goal = self.substitute(goal, substitutions)
            key = repr(goal)

            if key in visited:
                return False

            visited = visited | {key}

            for fact in self.facts:
                result = self.unify(goal, fact, substitutions.copy())

                if result is not None:
                    self.proof_trace.append({
                        "type": "fact",
                        "goal": goal,
                        "fact": fact
                    })
                    return True

            for rule in self.rules:
                result = self.unify(
                    rule["conclusion"], goal, substitutions.copy()
                )

                if result is None:
                    continue

                if all(
                    prove(
                        self.substitute(condition, result),
                        result,
                        depth + 1,
                        visited
                    )
                    for condition in rule["conditions"]
                ):
                    self.proof_trace.append({
                        "type": "rule",
                        "goal": goal,
                        "rule": rule,
                        "substitution": result
                    })
                    return True

            return False

        return prove(query)
