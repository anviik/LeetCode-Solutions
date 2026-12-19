class Solution:
    def confusingNumber(self, n: int) -> bool:
        #becomes diff number, but all valid digits 
        n = str(n)
        change = {"0":"0", "1":"1", "6":"9", "8":"8", "9":"6"}
        newnum = ""
        for i in reversed(n):
            if i in change:
                newnum += change[i]
            else:
                return False
        return True if newnum != n else False