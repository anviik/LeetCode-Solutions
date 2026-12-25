class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        val = 0
        ans = {}
        l, r = 0, 0
        while r < len(s):
            ans[s[r]] = ans.get(s[r], 0) + 1
            while len(ans) > k:
                ans[s[l]] -= 1
                if ans[s[l]] == 0:
                    del ans[s[l]]
                l += 1
            val = max(val, r-l+1)
            r += 1
        return val