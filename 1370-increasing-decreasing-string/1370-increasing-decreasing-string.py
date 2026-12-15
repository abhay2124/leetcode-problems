class Solution:
    def sortString(self, s: str) -> str:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1

        res = []
        n = len(s)
        while len(res) < n:
            for i in range(26):
                if cnt[i]:
                    res.append(chr(97 + i))
                    cnt[i] -= 1
            for i in range(25, -1, -1):
                if cnt[i]:
                    res.append(chr(97 + i))
                    cnt[i] -= 1
        return ''.join(res)