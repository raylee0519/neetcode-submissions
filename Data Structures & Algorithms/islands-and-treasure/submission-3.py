from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        INF = 2147483647
        queue = deque()

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        # 모든 시작점을 Queue에 저장
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r, c))

        # BFS
        while queue:
            r, c = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue

                if grid[nr][nc] != INF:
                    continue

                grid[nr][nc] = grid[r][c] + 1
                queue.append((nr, nc))