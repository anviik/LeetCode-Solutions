class Solution:
    def isArmstrong(self, n: int) -> bool:
        s = str(n)
        total = 0
        for i in s:
            total += (int(i) % 10) ** len(s)
        return True if total == n else False