from collections import defaultdict

class Solution:
    def countNoZeroPairs(self, n: int) -> int:
        d = list(map(int, str(n)))[::-1]  # least significant first
        dp = {(0, 1, 1): 1}               # (carry, a_active, b_active) at the previous position

        for i, digit in enumerate(d):
            new = defaultdict(int)
            for (carry, fa, fb), cnt in dp.items():
                a_opts = [1] if i == 0 else ([0, 1] if fa else [0])
                b_opts = [1] if i == 0 else ([0, 1] if fb else [0])
                for na in a_opts:
                    for nb in b_opts:
                        a_digits = range(1, 10) if na else (0,)
                        b_digits = range(1, 10) if nb else (0,)
                        for da in a_digits:
                            for db in b_digits:
                                s = da + db + carry
                                if s % 10 == digit:
                                    new[(s // 10, na, nb)] += cnt
            dp = new

        return sum(cnt for (carry, _, _), cnt in dp.items() if carry == 0)