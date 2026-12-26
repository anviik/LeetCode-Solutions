class Solution:
    def smallestCommonElement(self, mat: list[list[int]]) -> int:
        ans = Counter(i for row in mat for i in row)
        for i in range(len(mat[0])):
            if ans[mat[0][i]] == len(mat):
                return mat[0][i]
        return -1

        