class Solution:
    def secondHighest(self, s: str) -> int:
        fir = -1
        sec = -1
        for i in s:
            print(i, fir, sec)
            if i in [str(g) for g in range(10)]:
                if int(i) > fir:
                    if fir > -1 and sec != fir:
                        sec = fir
                    fir = int(i)
                else:
                    if int(i) > sec and int(i) != fir:
                        sec = int(i)
        return sec


        