from typing import List

class Solution:
    def separateSquares(self, squares: List[List[int]]) -> float:
        events = []
        xs = set()
        for x, y, l in squares:
            events.append((y, 1, x, x + l))
            events.append((y + l, -1, x, x + l))
            xs.add(x)
            xs.add(x + l)
        events.sort()
        xs = sorted(xs)
        idx = {v: i for i, v in enumerate(xs)}
        m = len(xs) - 1  

        cnt = [0] * (4 * m)
        cov = [0] * (4 * m)

        def update(node, lo, hi, l, r, v):
            if r <= lo or hi <= l:
                return
            if l <= lo and hi <= r:
                cnt[node] += v
            else:
                mid = (lo + hi) // 2
                update(2 * node, lo, mid, l, r, v)
                update(2 * node + 1, mid, hi, l, r, v)
            if cnt[node] > 0:
                cov[node] = xs[hi] - xs[lo]
            elif hi - lo == 1:
                cov[node] = 0
            else:
                cov[node] = cov[2 * node] + cov[2 * node + 1]

        strips = [] 
        total = 0
        prev_y = events[0][0]
        for y, t, x1, x2 in events:
            if y > prev_y:
                w = cov[1]
                strips.append((prev_y, y, w))
                total += w * (y - prev_y)
                prev_y = y
            update(1, 0, m, idx[x1], idx[x2], t)

        half = total / 2
        acc = 0
        for y0, y1, w in strips:
            area = w * (y1 - y0)
            if w > 0 and acc + area >= half:
                return y0 + (half - acc) / w
            acc += area
        return float(prev_y)