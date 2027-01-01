class Solution:
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)

       
        R = [None] * (n + 1)
        order = []      
        first = {}
        for start in range(n - 1, 0, -1):
            ch = s[start]
            if ch in first:
                order.remove(ch)
            order.insert(0, ch)
            first[ch] = start
            qs = [first[c] for c in order]
            qs.append(n)
            R[start] = [qs[d + 1] - qs[d] for d in range(len(order))]

        ans = 0
        order = []      
        last = {}
        for j in range(n - 1):
            ch = s[j]
            if ch in last:
                order.remove(ch)
            order.insert(0, ch)
            last[ch] = j
            ps = [last[c] for c in order]
            ps.append(-1)
            rj = R[j + 1]
            for d in range(min(len(order), len(rj))):
                ans += (ps[d] - ps[d + 1]) * rj[d]
        return ans