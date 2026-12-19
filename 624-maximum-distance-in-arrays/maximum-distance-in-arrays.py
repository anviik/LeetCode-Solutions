class Solution:
    def maxDistance(self, arrays: list[list[int]]) -> int:
        curmin = arrays[0][0]
        curmax = arrays[0][-1]
        res = 0

        for i in range(1, len(arrays)):
            res = max(curmax - arrays[i][0], arrays[i][-1] - curmin, res)
            curmin = min(curmin, arrays[i][0])
            curmax = max(curmax, arrays[i][-1])
        return res


