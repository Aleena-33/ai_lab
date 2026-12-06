
grid = []
print("Enter Sudoku row by row (use 0 for empty cells):")
for i in range(9):
    grid.append(list(map(int, input().split())))

def solve():
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                for n in range(1, 10):
                    if (n not in grid[r] and
                        all(grid[i][c] != n for i in range(9)) and
                        all(grid[i][j] != n
                            for i in range(r//3*3, r//3*3+3)
                            for j in range(c//3*3, c//3*3+3))):
                        grid[r][c] = n
                        if solve():
                            return True
                        grid[r][c] = 0
                return False
    return True

if solve():
    print("Solved Sudoku:")
    for row in grid:
        print(*row)
else:
    print("No solution exists")
