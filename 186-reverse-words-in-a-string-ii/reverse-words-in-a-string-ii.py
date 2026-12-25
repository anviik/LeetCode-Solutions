class Solution:
    def reverseWords(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        l, r = 0, len(s) - 1
        while r >= l:
            s[r], s[l] = s[l], s[r]
            l += 1
            r -= 1
        
        i, cr, cl = 0, 0, 0
        while i < len(s):
            while cr < len(s) and s[cr] != " ":
                cr += 1
                i += 1
            cr -= 1
            while cr >= cl:
                s[cr], s[cl] = s[cl], s[cr]
                cr -= 1
                cl += 1
            i += 1
            cr = i
            cl = i
