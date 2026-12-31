class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        # valores máximos e mínimos que faz sentido um barco levar
        # minimo = valor unico mais pesado, se qtd de dias = qtd pesos
        # máximo = soma total de todos os pesos
        resp = r

        def canShip(m: int) -> bool:
            ships = 1
            currCap = m

            for w in weights:
                if currCap - w < 0: # precisa de mais um navio/dia
                    ships += 1
                    currCap = m
                currCap -= w

            return ships <= days

        # busca binária de capacidade
        while l < r:
            m = (r - l)//2 + l

            if canShip(m):
                resp = min(resp, m)
                r = m
            else:
                l = m + 1

        return resp
