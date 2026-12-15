class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        from collections import deque
        row, col = len(grid), len(grid[0])
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        q = deque()
        count = 0
        for i in range(row) :
            for j in range(col) :
                if grid[i][j] == 0 :
                    q.append((i,j))
        while q :
            level = len(q)
            count += 1
            for _ in range(level) :
                x, y = q.popleft()
                for dx, dy in directions :
                    ix, iy = x + dx, y + dy
                    if ix < 0 or ix > row - 1 or iy < 0 or iy > col - 1 :
                        continue
                    if grid[ix][iy] != 2147483647:
                        continue
                    q.append((ix, iy))
                    grid[ix][iy] = count