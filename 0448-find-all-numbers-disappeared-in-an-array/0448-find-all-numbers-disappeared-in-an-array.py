class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        res = []
        s = set(nums)
        n = len(nums)

        for i in range(1, n+1):
            if i not in s:
                res.append(i)

        return res