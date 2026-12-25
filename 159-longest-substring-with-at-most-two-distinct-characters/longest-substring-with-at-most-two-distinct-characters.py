class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        ans = {}
        l,r = 0, 0
        val = 0       
        while r < len(s):
            ans[s[r]] = ans.get(s[r], 0) + 1
            while len(ans) > 2:
                ans[s[l]] -= 1
                if ans[s[l]] == 0:
                    del ans[s[l]]
                l += 1
            r += 1
            val = max(val, r-l)
        return val
