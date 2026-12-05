FOL_statements = {
    'a': "∀x: food(x) → likes(John, x)",
    'b': "food(Apple) ∧ food(Vegetables)",
    'c': "∀x∀y: eats(x, y) ∧ ¬killed(x) → food(y)",
    'd': "eats(Anil, Peanuts) ∧ alive(Anil)",
    'e': "∀x: eats(Anil, x) → eats(Harry, x)",
    'f': "∀x: ¬killed(x) → alive(x)",
    'g': "∀x: alive(x) → ¬killed(x)",
    'h': "likes(John, Peanuts)"
}

print("=== STEP 1: Given FOL Statements ===")
for key, val in FOL_statements.items():
    print(f"{key}. {val}")


print("\n=== STEP 2: After Removing Implications ===")

CNF_imp_removed = {
    'a': "¬food(x) ∨ likes(John, x)",
    'b1': "food(Apple)",
    'b2': "food(Vegetables)",
    'c': "¬eats(x, y) ∨ killed(x) ∨ food(y)",
    'd1': "eats(Anil, Peanuts)",
    'd2': "alive(Anil)",
    'e': "¬eats(Anil, x) ∨ eats(Harry, x)",
    'f': "killed(x) ∨ alive(x)",
    'g': "¬alive(x) ∨ ¬killed(x)",
    'h': "likes(John, Peanuts)"
}

for key, val in CNF_imp_removed.items():
    print(f"{key}. {val}")


print("\n=== STEP 3: Standardized Variables ===")

standardized = {
    'a': "¬food(x1) ∨ likes(John, x1)",
    'b1': "food(Apple)",
    'b2': "food(Vegetables)",
    'c': "¬eats(x2, y2) ∨ killed(x2) ∨ food(y2)",
    'd1': "eats(Anil, Peanuts)",
    'd2': "alive(Anil)",
    'e': "¬eats(Anil, x3) ∨ eats(Harry, x3)",
    'f': "killed(x4) ∨ alive(x4)",
    'g': "¬alive(x5) ∨ ¬killed(x5)",
    'h': "likes(John, Peanuts)"
}

for key, val in standardized.items():
    print(f"{key}. {val}")


print("\n=== STEP 4: Final CNF Clauses ===")

CNF_clauses = [
    "¬food(x1) ∨ likes(John, x1)",
    "food(Apple)",
    "food(Vegetables)",
    "¬eats(x2, y2) ∨ killed(x2) ∨ food(y2)",
    "eats(Anil, Peanuts)",
    "alive(Anil)",
    "¬eats(Anil, x3) ∨ eats(Harry, x3)",
    "killed(x4) ∨ alive(x4)",
    "¬alive(x5) ∨ ¬killed(x5)",
    "likes(John, Peanuts)"
]

for i, clause in enumerate(CNF_clauses, start=1):
    print(f"{i}. {clause}")


print("\n=== STEP 5: Resolution Proof ===")

steps = [
    ("1", "Negate Goal", "¬likes(John, Peanuts)"),
    ("2", "Resolve with clause 1 using {x1/Peanuts}",
     "¬food(Peanuts)"),
    ("3", "Resolve with clause 4 using {y2/Peanuts}",
     "¬eats(x2, Peanuts) ∨ killed(x2)"),
    ("4", "Resolve with clause 5 using {x2/Anil}",
     "killed(Anil)"),
    ("5", "Resolve with clause 9 using {x5/Anil}",
     "¬alive(Anil)"),
    ("6", "Resolve with clause 6",
     "⊥ (Contradiction)")
]

for num, action, result in steps:
    print(f"Step {num}: {action}")
    print(f"  ⇒ {result}\n")

print("Contradiction reached!")
print("Therefore, John likes Peanuts is TRUE.")

