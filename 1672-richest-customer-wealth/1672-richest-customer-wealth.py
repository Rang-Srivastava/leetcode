class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        total = 0
        res=0
        n=len(accounts)
        for i in range(n):

            total = sum(accounts[i])
            res=max(total,res)
        return res