class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        sum_=0
        product_=1
        while n>0:
            x=n%10
            sum_+=x
            product_*=x
            n=n//10
        return product_-sum_