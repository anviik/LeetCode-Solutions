class Solution:
    def stringShift(self, s: str, shift: list[list[int]]) -> str:
        total = 0
        for d, c in shift:
            if d == 0:
                total -= c
            elif d == 1:
                total += c
        total = total % len(s)
        return s[-total:] + s[:-total]






