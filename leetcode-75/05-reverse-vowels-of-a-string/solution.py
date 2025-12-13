class Solution:

    VOWELS = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']

    def reverseVowels(self, s: str) -> str:
        arr: list[str] = list(s)
        vowels: list[str] = []
        vowel_idx: list[int] = []

        for i in range(len(arr)):
            if arr[i] in self.VOWELS:
                vowel_idx.append(i)
                vowels.append(arr[i])

        for j in range(len(vowel_idx)):
            arr[vowel_idx[j]] = vowels[-(j+1)]

        return "".join(arr)
