import math
def minimax(d, i, maxm, v, a, b, h):
    if d == h:
        return v[i]
    if maxm:
        best = -math.inf
        for j in range(2):
            best = max(best, minimax(d+1, i*2+j, False, v, a, b, h))
            a = max(a, best)
            if a >= b:
                break
    else:
        best = math.inf
        for j in range(2):
            best = min(best, minimax(d+1, i*2+j, True, v, a, b, h))
            b = min(b, best)
            if a >= b:
                break
    return best

h = int(input("Enter tree height: "))
v = list(map(int, input("Enter leaf node values: ").split()))

if len(v) != 2**h:
    print("Enter", 2**h, "values")
else:
    print("Optimal value:", minimax(0, 0, True, v, -math.inf, math.inf, h))
