class Solution:
    def countDistinct(self, n: int) -> int:
        digits = list(map(int, str(n)))
        k = len(digits)

        total = 0
        for L in range(1, k):
            total += 9 ** L

        for i, d in enumerate(digits):
            if d == 0:
                return total
            total += (d - 1) * 9 ** (k - 1 - i)

        return total + 1