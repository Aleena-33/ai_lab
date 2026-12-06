def solve(assignment):
    if len(assignment) == len(regions):
        return True
    node = next(v for v in regions if v not in assignment)
    for color in colors:
        if all(assignment.get(n) != color for n in graph[node]):
            assignment[node] = color
            if solve(assignment):
                return True
            del assignment[node]
    return False
regions = input("Enter regions: ").split()
colors = input("Enter colors: ").split()
graph = {}
for r in regions:
    graph[r] = input("Enter neighbors of " + r + ": ").split()
assignment = {}
if solve(assignment):
    print("Solution:", assignment)
else:
    print("No solution exists")
