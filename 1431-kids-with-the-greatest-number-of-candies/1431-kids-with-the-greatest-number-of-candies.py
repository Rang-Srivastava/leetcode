class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:

        res = []
        maximum = max(candies)

        for i in range(len(candies)):
            total = candies[i] + extraCandies

            if total >= maximum:
                res.append(True)
            else:
                res.append(False)

        return res