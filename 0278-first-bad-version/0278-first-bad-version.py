# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        if n == 1:
            return 1
        return self.find_alg(1, n)

    def find_alg(self, l, r):
        if r <= l+1:
            if isBadVersion(l) == True:
                return l
            return r
        if isBadVersion((l+r)//2) == True:
            return self.find_alg(l, (l+r)//2)
        else:
            return self.find_alg((l+r)//2, r)
        