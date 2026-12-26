class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        l, r = 0, 0
        z = 0
        maxval = 0
        while r < len(nums):
            if nums[r] == 0:
                z += 1
            while z > 1:
                if nums[l] == 0:
                    z -= 1
                l += 1
            r += 1
            maxval = max(maxval, r-l)
        return maxval
            