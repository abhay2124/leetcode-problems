from typing import List

class Solution:
    def checkArithmeticSubarrays(self, nums: List[int], l: List[int], r: List[int]) -> List[bool]:
        ans = []
        for lo, hi in zip(l, r):
            sub = sorted(nums[lo:hi + 1])
            d = sub[1] - sub[0]
            ans.append(all(sub[i + 1] - sub[i] == d for i in range(1, len(sub) - 1)))
        return ans