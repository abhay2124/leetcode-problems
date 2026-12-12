from typing import List

class Solution:
    def minCost(self, n: int, cost: List[List[int]]) -> int:
        states = [(a, b) for a in range(3) for b in range(3) if a != b]
        half = n // 2

        dp = {(a, b): cost[0][a] + cost[n - 1][b] for a, b in states}

        for k in range(1, half):
            new = {}
            for a, b in states:
                c = cost[k][a] + cost[n - 1 - k][b]
                best = min(v for (pa, pb), v in dp.items() if pa != a and pb != b)
                new[(a, b)] = best + c
            dp = new

        return min(dp.values())