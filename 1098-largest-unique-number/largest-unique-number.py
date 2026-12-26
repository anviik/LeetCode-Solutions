class Solution:
    def largestUniqueNumber(self, nums: list[int]) -> int:
        num = Counter(nums)
        best = -1
        for k, v in num.items():
            if v == 1 and k > best:
                best = k
        return best
        