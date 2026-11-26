class Solution:
    def canAliceWin(self, n: int) -> bool:
        lst = [0, 10, 19, 27, 34, 40, 45, 49, 52]
        for idx, i in enumerate(lst):
            if n < lst[idx+1] and n >= lst[idx]:
                if idx % 2 == 0:
                    return False
                return True

        