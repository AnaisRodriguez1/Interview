grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]

grid2 = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]

def num_islands_dfs(grid):
    if not grid:
        return 0
    
    rows = len(grid)
    cols = len(grid[0])
    visited = set ()
    islands = 0
    max_area = 0

    def dfs(i,j):
        #Out of limits, water or visited
        if(i<0 or i>= rows or j<0 or j>= cols or grid[i][j] == '0' or (i,j) in visited):
            return 0

        visited.add((i,j))
        
        #Explore the 4th directions
        return(1+
        dfs(i+1,j) +
        dfs(i-1,j) +
        dfs(i,j+1) +
        dfs(i,j-1))

    for i in range(rows):
        for j in range(cols):

            if grid[i][j] == '1' and (i,j) not in visited:
                current_area = dfs(i, j)
                max_area = max(max_area, current_area)
    return max_area


print(num_islands_dfs(grid))