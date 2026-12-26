class Solution:
    def anagramMappings(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n2 = {v:i for i, v in enumerate(nums2)}
        res = [n2[i] for i in nums1]
        return res