def get_row(grid, r, c):
    """returns the row that a given cell sits in"""
    return grid[r]

def get_column(grid, r, c):
    """returns the column that a given cell sits in"""
    return [grid[i][c] for i in range(9) ]
    
def get_block(grid, r, c):
    """returns the 3x3 block that a given cell sits in"""
    (r, c) = (r // 3 * 3, c // 3 * 3)
    return [grid[r+i][c+j] for i in range(3) for j in range(3)]
    
def conflicts_with_others(grid, num, r, c):
    """checks whether a filled cell is allowed
    
    includes the current cell when checking the row, column, and block
    """
    
    if (num in get_row(grid, r, c)) or (num in get_column(grid, r, c)) or (num in get_block(grid, r, c)):
        return False
    return True
           
    
def is_allowed(grid, num, r, c):
    """checks whether a given number is allowed in an empty cell
    
    excludes the current cell when checking the row, column, and block
    """
    
    new_row = get_row(grid, r, c).copy()
    new_row.pop(c)
    new_column = get_column(grid,r, c).copy()
    new_column.pop(r)
    new_pop = (r % 3 * 3) + (c % 3)
    new_block = get_block(grid, r, c).copy()
    new_block.pop(new_pop)

    if (num in new_row) or (num in new_column) or (num in new_block):
        return False
    return True


def first_zero(grid):
    """returns the index coordinates of the first zero, reads left to right up to down"""
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return(i, j)

grid2 = [
    [1, 2, 3, 4, 5, 6, 7, 8, 9],
    [4, 5, 6, 7, 8, 9, 1, 2, 3],
    [7, 8, 9, 1, 2, 3, 4, 5, 6],
    [2, 3, 4, 5, 6, 7, 8, 9, 1],
    [5, 6, 7, 8, 9, 1, 2, 3, 4],
    [8, 9, 1, 2, 3, 4, 5, 6, 7],
    [3, 4, 5, 6, 7, 8, 9, 1, 2],
    [6, 7, 8, 9, 1, 2, 3, 4, 5],
    [9, 1, 2, 3, 4, 5, 6, 7, 8]
]
# Grid 2: completed Sudoku



grid3 = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]




