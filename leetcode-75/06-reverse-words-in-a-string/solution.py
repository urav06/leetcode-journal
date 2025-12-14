class Solution:

    def reverseWords(self, s: str) -> str:

        str_arr: list[str] = s.split(sep=" ")
        str_arr = list(filter(lambda x: x!="", str_arr))
        str_arr.reverse()
        return " ".join(str_arr)
