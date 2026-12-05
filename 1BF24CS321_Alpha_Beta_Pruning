

import math

game_tree = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": ["L1", "L2"],
    "E": ["L3", "L4"],
    "F": ["L5", "L6"],
    "G": ["L7", "L8"],
    "L1": 10,
    "L2": 9,
    "L3": 14,
    "L4": 18,
    "L5": 5,
    "L6": 4,
    "L7": 50,
    "L8": 3
}


def print_tree():
    print("\nGame Tree Structure:\n")
    print("             A (MAX)")
    print("           /         \")
    print("       B (MIN)       C (MIN)")
    print("       /    \        /    \")
    print("   D (MAX) E (MAX) F (MAX) G (MAX)")
    print("    / \     / \     / \     / \")
    print("   10  9   14  18   5   4   50  3")


def alphabeta(node, depth, alpha, beta, maximizing_player):

    indent = "  " * depth

    if isinstance(game_tree[node], int):
        print(f"{indent}Reached leaf {node}: {game_tree[node]}")
        return game_tree[node]

    if maximizing_player:

        print(f"{indent}Exploring MAX node {node}")

        max_eval = -math.inf

        for child in game_tree[node]:
            print(f"{indent}--> Exploring child {child}")

            value = alphabeta(child, depth + 1, alpha, beta, False)

            max_eval = max(max_eval, value)
            alpha = max(alpha, value)

            print(f"{indent}Updated MAX {node}: value={max_eval}, alpha={alpha}, beta={beta}")

            if beta <= alpha:
                print(f"{indent}!!! Pruning at MAX node {node}")
                break

        return max_eval

    else:

        print(f"{indent}Exploring MIN node {node}")

        min_eval = math.inf

        for child in game_tree[node]:
            print(f"{indent}--> Exploring child {child}")

            value = alphabeta(child, depth + 1, alpha, beta, True)

            min_eval = min(min_eval, value)
            beta = min(beta, value)

            print(f"{indent}Updated MIN {node}: value={min_eval}, alpha={alpha}, beta={beta}")

            if beta <= alpha:
                print(f"{indent}!!! Pruning at MIN node {node}")
                break

        return min_eval


# Main program
print_tree()

print("\nStarting Alpha-Beta Pruning...\n")

best_value = alphabeta("A", 0, -math.inf, math.inf, True)

print("\nBest achievable value at root (A):", best_value)
