import heapq
from typing import List

class Solution:
    def minTime(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        for u, v, s, e in edges:
            graph[u].append((v, s, e))

        INF = float('inf')
        dist = [INF] * n
        dist[0] = 0
        heap = [(0, 0)]

        while heap:
            t, u = heapq.heappop(heap)
            if t > dist[u]:
                continue
            if u == n - 1:
                return t
            for v, s, e in graph[u]:
                if t > e:
                    continue
                nt = max(t, s) + 1
                if nt < dist[v]:
                    dist[v] = nt
                    heapq.heappush(heap, (nt, v))

        return -1