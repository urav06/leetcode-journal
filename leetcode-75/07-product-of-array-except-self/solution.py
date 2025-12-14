class Solution:

    def productExceptSelf(self, nums: list[int]) -> list[int]:

        # TODO: Make O(1) extra memory

        prefix_prods = [1 for _ in range(len(nums))]
        suffix_prods = [1 for _ in range(len(nums))]

        for i in range(1, len(nums)):
            prefix_prods[i] = prefix_prods[i-1]*nums[i-1]

        for i in range(len(nums)-2, -1, -1):
            suffix_prods[i] = suffix_prods[i+1]*nums[i+1]

        return [prefix_prods[i]*suffix_prods[i] for i in range(len(nums))]
