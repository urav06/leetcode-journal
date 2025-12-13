class Solution:

    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        """ TO ITERATE IS HUMAN. TO RECURSE DIVINE """

        if n == 0:
            return True

        for i in range(len(flowerbed)):
            if (
                flowerbed[i] == 0
                and (i-1<0 or flowerbed[i-1] == 0)
                and (i+1>=len(flowerbed) or flowerbed[i+1] == 0)
            ):
                flowerbed[i] = 1
                return self.canPlaceFlowers(flowerbed, n-1)

        return False

    def canPlaceFlowers_2(self, flowerbed: list[int], n: int) -> bool:
        """ Sometimes humans are faster """

        for i in range(len(flowerbed)):

            if n<=0:
                return True

            if (
                flowerbed[i] == 0
                and (i-1<0 or flowerbed[i-1] == 0)
                and (i+1>=len(flowerbed) or flowerbed[i+1] == 0)
            ):
                flowerbed[i] = 1
                n -= 1

        return n<=0
