from typing import List

class Solution:
    def countNumbers(self, l: str, r: str, b: int) -> int:
        MOD = 10**9 + 7
        MAXLEN = 400  

        g = [[0] * (b + 1) for _ in range(MAXLEN + 1)]
        for d in range(b + 1):
            g[0][d] = 1
        for k in range(1, MAXLEN + 1):
            g[k][b] = 0
            for d in range(b - 1, -1, -1):
                g[k][d] = (g[k - 1][d] + g[k][d + 1]) % MOD

        def to_base(n: int) -> List[int]:
            if n == 0:
                return [0]
            ds = []
            while n:
                n, rem = divmod(n, b)
                ds.append(rem)
            return ds[::-1]

        def count_upto(n: int) -> int:
            if n <= 0:
                return 0
            digs = to_base(n)
            ln = len(digs)
            total = 0
            for L in range(1, ln):
                for d in range(1, b):
                    total += g[L - 1][d]
            prev = 0
            ok = True
            for i, cur in enumerate(digs):
                lo = max(prev, 1 if i == 0 else 0)
                for d in range(lo, cur):
                    total += g[ln - 1 - i][d]
                if cur < prev:
                    ok = False
                    break
                prev = cur
            if ok:
                total += 1
            return total % MOD

        L, R = int(l), int(r)
        return (count_upto(R) - count_upto(L - 1)) % MOD