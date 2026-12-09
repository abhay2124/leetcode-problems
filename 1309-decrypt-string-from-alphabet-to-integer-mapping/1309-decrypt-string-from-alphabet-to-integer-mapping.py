class Solution:
    def freqAlphabets(self, s: str) -> str:
        res = []
        i, n = 0, len(s)
        while i < n:
            if i + 2 < n and s[i + 2] == '#':
                res.append(chr(96 + int(s[i:i + 2])))
                i += 3
            else:
                res.append(chr(96 + int(s[i])))
                i += 1
        return ''.join(res)