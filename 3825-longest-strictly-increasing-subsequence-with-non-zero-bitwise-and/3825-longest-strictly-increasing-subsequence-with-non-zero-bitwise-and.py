from bisect import bisect_left
from typing import List

class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        ans = 0
        for b in range(30):
            tails = []
            for x in nums:
                if (x >> b) & 1:
                    pos = bisect_left(tails, x)
                    if pos == len(tails):
                        tails.append(x)
                    else:
                        tails[pos] = x
            ans = max(ans, len(tails))
        return ans
    