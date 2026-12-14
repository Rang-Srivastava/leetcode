class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        total=0
        n=len(nums)
        diff=0
        expected_sum= n*(n+1)//2
        for i in range(n):
            total = total+nums[i]
            diff = expected_sum-total 
        return diff


        