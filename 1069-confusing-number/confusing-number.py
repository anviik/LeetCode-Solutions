class Solution:
    def confusingNumber(self, n: int) -> bool:
        #becomes diff number, but all valid digits 
        n = str(n)
        change = {"0":"0", "1":"1", "6":"9", "8":"8", "9":"6"}
        newnum = ""
        for i in range(len(n)):
            if n[i] in change:
                newnum += change[n[i]]
                print(newnum)
            else:
                return False
        return True if int(newnum[::-1]) != int(n) else False