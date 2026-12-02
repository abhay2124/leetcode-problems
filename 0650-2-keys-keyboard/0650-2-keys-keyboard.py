class Solution:
    def minSteps(self, n: int) -> int:
        ans = 0
        f = 2
        while n > 1:
            while n % f == 0:
                ans += f
                n //= f
            f += 1
        return ans