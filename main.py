import functions

def solve(grid):
    coordinate = first_zero(grid)
    if coordinate == None:
        return True
    else:
        (r, c) = coordinate
    for i in range(1, 10):
        if is_allowed(grid, i, r, c):
            grid[r][c] = i
            if solve(grid) == True:
                return True 
            grid [r][c] = 0
    return False
    
print(solve(grid3))
for i in range(len(grid3)):
    print(grid3[i])
