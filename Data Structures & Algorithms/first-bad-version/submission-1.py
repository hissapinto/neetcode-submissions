# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

# f, f, f, f, t, t, t

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l, r = 1, n
        
        while l < r:
            m = (r - l)//2 + l

            if isBadVersion(m):
                r = m # primeiro bad está dentro da faixa e pode ser o m
            else:
                l = m + 1 # m não pode ser o primeiro bad, descartamos -> m + 1
        
        # Quando sair do loop o primeiro bad estará em L pois
        # o m guardava o último good no fim do loop,
        # e o L ficou com o valor m + 1
        return l




            
