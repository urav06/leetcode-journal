class Solution:

    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:

        max_candies = max(candies)
        return [candy_count+extraCandies>=max_candies for candy_count in candies]
