class Solution:

    @staticmethod
    def is_divisible(dividend: str, divisor: str) -> bool:

        if divisor == "":
            return True

        if len(dividend) % len(divisor) != 0:
            return False

        reps: int = len(dividend) // len(divisor)

        return dividend == (divisor*reps)

    def gcdOfStrings(self, str1: str, str2: str) -> str:

        small, big = sorted([str1, str2], key=lambda x: len(x))
        matches = []

        for i in range(len(small)+1):
            if self.is_divisible(big, small[:i]) and self.is_divisible(small, small[:i]):
                matches.append(small[:i])

        return matches[-1]
