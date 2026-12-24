from typing import List

class Solution:
    def goodTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        pos2 = [0] * n
        for i, v in enumerate(nums2):
            pos2[v] = i

        tree = [0] * (n + 1)

        def update(i):
            i += 1
            while i <= n:
                tree[i] += 1
                i += i & -i

        def query(i):
            # count of inserted values with index < i
            s = 0
            while i > 0:
                s += tree[i]
                i -= i & -i
            return s

        ans = 0
        for j, v in enumerate(nums1):
            p = pos2[v]
            left = query(p)
            right = (n - 1 - p) - (j - left)
            ans += left * right
            update(p)
        return ans