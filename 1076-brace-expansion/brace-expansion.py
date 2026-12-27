class Solution:
    def expand(self, s: str) -> list[str]:
        grid = []
        i = 0
        while i < len(s):
            if s[i] == "{":
                end = s.index("}", i)
                grid.append(sorted(s[i+1: end].split(",")))
                i = end + 1
            else:
                grid.append(s[i])
                i += 1
        cur, res = [], []
        def bt(i):
            if i == len(grid):
                res.append("".join(cur))
                return
            for ch in grid[i]:
                cur.append(ch)
                bt(i+1)
                cur.pop()
        bt(0)
        return res



