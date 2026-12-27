class Solution:
    def countLetters(self, s: str) -> int:
        total = 0
        count = 1
        i = 0
        for i in range(len(s)-1):
            if s[i] == s[i+1]:
                count += 1
            else:
                total += count * (count + 1) // 2
                count = 1
        total += count * (count + 1) // 2
        return total
        