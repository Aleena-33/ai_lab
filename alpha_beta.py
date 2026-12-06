values = list(map(int, input("Enter leaf node values: ").split()))
pruned = 0
def minimax(a, b, is_max, alpha, beta):
    global pruned
    if b - a == 1:
        return values[a]
    mid = (a + b) // 2
    if is_max:
        best = float('-inf')
        for x, y in [(mid, b), (a, mid)]:
            best = max(best, minimax(x, y, False, alpha, beta))
            alpha = max(alpha, best)
            if alpha >= beta:
                pruned += 1
                break
    else:
        best = float('inf')
        for x, y in [(mid, b), (a, mid)]:
            best = min(best, minimax(x, y, True, alpha, beta))
            beta = min(beta, best)
            if alpha >= beta:
                pruned += 1
                break
    return best
result = minimax(0, len(values), False,
                 float('-inf'), float('inf'))
print("\nLeaf node values:", values)
print("Number of leaf nodes:", len(values))
print("Root value:", result)
print("Final Minimax value:", result)
print("Number of pruned branches:", pruned)
