class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        currCost = 0
        l = 0
        resp = 0

        def diff(i):
            return abs(ord(s[i]) - ord(t[i]))

        for r in range(len(s)):
            currCost += diff(r)

            # Não precisa verificar se l > r porque
            # o máximo que chega é l == r, com currCost = 0
            while currCost > maxCost:
                currCost -= diff(l)
                l += 1
            
            resp = max(resp, r - l + 1)
        
        return resp

