class Solution:
    def getFactors(self, n: int) -> list[list[int]]:
        cur, res = [], []
        def bt(start, remain):
            i = start
            while i * i <= remain:
                if remain % i == 0:
                    res.append(cur+[i, remain//i])
                    cur.append(i)
                    bt(i, remain//i)
                    cur.pop()
                i += 1
        bt(2,n)
        return res