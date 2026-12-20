from typing import List

class Solution:
    def colorGrid(self, n: int, m: int, sources: List[List[int]]) -> List[List[int]]:
        grid = [[0] * m for _ in range(n)]
        frontier = []
        for r, c, color in sources:
            grid[r][c] = color
            frontier.append((r, c))

        while frontier:
            new_color = {}
            for r, c in frontier:
                col = grid[r][c]
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == 0:
                        if new_color.get((nr, nc), 0) < col:
                            new_color[(nr, nc)] = col
            for (r, c), col in new_color.items():
                grid[r][c] = col
            frontier = list(new_color.keys())

        return grid