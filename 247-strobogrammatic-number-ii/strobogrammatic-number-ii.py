class Solution:
    def findStrobogrammatic(self, n: int) -> list[str]:
        pairs = [("0", "0"), ("1","1"), ("8", "8"), ("6", "9"), ("9", "6")]
        res = []
        cur = [""] * n
        def bt(l,r):
            if l > r:
                res.append("".join(cur))
                return
            for left, right in pairs:
                if l == 0 and n > 1 and left == "0":
                    continue
                if l == r and left != right:
                    continue
                cur[l], cur[r] = left, right
                bt(l+1, r-1)
                cur[l], cur[r] = "", ""
        bt(0,n-1)
        return res

            