from typing import List

class Solution:
    def countSubIslands(self, grid1: List[List[int]], grid2: List[List[int]]) -> int:
        m, n = len(grid2), len(grid2[0])
        count = 0

        for i in range(m):
            for j in range(n):
                if grid2[i][j] != 1:
                    continue
                is_sub = True
                grid2[i][j] = 0
                stack = [(i, j)]
                while stack:
                    x, y = stack.pop()
                    if grid1[x][y] == 0:
                        is_sub = False
                    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if 0 <= nx < m and 0 <= ny < n and grid2[nx][ny] == 1:
                            grid2[nx][ny] = 0
                            stack.append((nx, ny))
                if is_sub:
                    count += 1

        return count