class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:

        min_arr: list[int] = [nums[0]]

        for idx in range(1, len(nums)):
            min_arr.append(min(min_arr[idx-1], nums[idx]))

        rmax = nums[-1]

        for idx in range(len(nums)-2, 0, -1):
            if min_arr[idx-1] < nums[idx] < rmax:
                return True

            rmax = max(rmax, nums[idx])

        return False

    def increasingTriplet2(self, nums: list[int]) -> bool:
        """ Bit of a trick here. """
        smallest = float("inf")
        second_smallest = float("inf")

        for i in range(0, len(nums)):
            if nums[i] < smallest:
                smallest = nums[i]
            elif smallest < nums[i] < second_smallest:
                second_smallest = nums[i]

            if smallest < second_smallest < nums[i]:
                return True

        return False
