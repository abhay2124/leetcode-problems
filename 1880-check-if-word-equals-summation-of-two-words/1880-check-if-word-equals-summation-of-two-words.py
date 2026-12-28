class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        def value(w: str) -> int:
            return int(''.join(str(ord(c) - 97) for c in w))

        return value(firstWord) + value(secondWord) == value(targetWord)