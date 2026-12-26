class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        ans = Counter(s)
        odd = 0
        for v in ans.values():
            if v % 2 == 1:
                odd += 1
                if odd > 1:
                    return False
        return True