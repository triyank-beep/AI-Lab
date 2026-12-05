import itertools
import re

def evaluate(expr, model):
    expr = expr.replace("<->", " == ")
    expr = expr.replace("->", " <= ")

    expr = re.sub(r"~(\w+)", r"(not \1)", expr)
    expr = expr.replace("^", " and ")
    expr = expr.replace(" v ", " or ")

    for sym, val in model.items():
        expr = re.sub(r"\b" + re.escape(sym) + r"\b", str(val), expr)

    return eval(expr)


def tt_entails(kb, query, symbols):
    entails = True

    models = list(itertools.product([True, False], repeat=len(symbols)))

    print("Truth Table Evaluation:\n")

    header = " | ".join(symbols) + " | KB | Query | KB => Query"
    print(header)
    print("-" * len(header))

    for values in models:
        model = dict(zip(symbols, values))

        kb_val = evaluate(kb, model)
        query_val = evaluate(query, model)

        implication = (not kb_val) or query_val

        if kb_val and not query_val:
            entails = False

        row = " | ".join(
            ["T" if v else "F" for v in values]
        )

        row += (
            f" | {'T' if kb_val else 'F'}"
            f" | {'T' if query_val else 'F'}"
            f" | {'T' if implication else 'F'}"
        )

        print(row)

    print("\nResult:")

    if entails:
        print("The Knowledge Base entails the Query (KB |= Query)")
    else:
        print("The Knowledge Base does NOT entail the Query (KB |/= Query)")


# Knowledge Base
kb = "(A v C) ^ (B v ~C)"

# Symbols
symbols = ["A", "B", "C"]

# Queries
queries = ["A", "C", "A -> B", "B v C"]

# Evaluate all queries
for query in queries:
    print(f"\nEvaluating Query: {query}\n")
    tt_entails(kb, query, symbols)
    print("\n" + "=" * 50 + "\n")
