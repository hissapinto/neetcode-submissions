# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

# f, f, f, f, t, t, t

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l, r = 1, n
        lastGood = 0
        firstBad = n + 1
        
        while l <= r:
            m = (r - l)//2 + l

            if isBadVersion(m):
                firstBad = m if m < firstBad else firstBad
                r = m - 1
            else:
                lastGood = m if m > lastGood else lastGood
                l = m + 1
            
            if lastGood + 1 == firstBad: return firstBad

        return firstBad + 1




            
