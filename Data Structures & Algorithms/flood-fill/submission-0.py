class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        row, col = len(image) - 1, len(image[0]) - 1
        now = image[sr][sc]
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        def dfs(x, y) :
            if x > row or x < 0 or y > col or y < 0 :
                return
            if image[x][y] != now :
                return
            if image[x][y] == color :
                return
            image[x][y] = color
            for ix, iy in directions :
                dx, dy = ix + x, iy + y
                dfs(dx, dy)
        dfs(sr, sc)
        return image