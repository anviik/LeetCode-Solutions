class Solution:
    def numKLenSubstrNoRepeats(self, s: str, k: int) -> int:
        if k > len(s):
            return 0
        seen = set()
        l, r = 0, 0
        count = 0
        while r < len(s):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
            if (r-l+1) == k:
                seen.remove(s[l])
                l += 1
                count += 1
            r += 1
        return count