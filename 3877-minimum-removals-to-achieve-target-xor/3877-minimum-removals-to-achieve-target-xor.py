from typing import List

class Solution:
    def minRemovals(self, nums: List[int], target: int) -> int:
        SIZE = 1 << 14
        NEG = float('-inf')
        dp = [NEG] * SIZE
        dp[0] = 0
        for num in nums:
            new = dp[:]
            for x in range(SIZE):
                if dp[x] != NEG:
                    y = x ^ num
                    if dp[x] + 1 > new[y]:
                        new[y] = dp[x] + 1
            dp = new
        if target >= SIZE or dp[target] == NEG:
            return -1
        return len(nums) - dp[target]