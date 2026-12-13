from typing import List

class Solution:
    def numberOfAlternatingGroups(self, colors: List[int]) -> int:
        n = len(colors)
        count = 0
        for i in range(n):
            a, b, c = colors[i], colors[(i + 1) % n], colors[(i + 2) % n]
            if a != b and b != c:
                count += 1
        return count