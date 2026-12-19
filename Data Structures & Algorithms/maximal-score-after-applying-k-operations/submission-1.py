class Solution:
    def maxKelements(self, nums: List[int], k: int) -> int:
        resp: int = 0
        
        # transforma todos os numeros em negativo (heap guarda o menor)
        max_heap = [-n for n in nums]
        # Cria estrutura de dados heap | criar heap = O(n)
        heapq.heapify(max_heap)

        while k:
            # transforma em positivo de novo
            n = -heapq.heappop(max_heap)
            resp += n
            k -= 1
            # volta a ser negativo | push heap = logn
            heapq.heappush(max_heap, -math.ceil(n / 3))


        # O total = O(n + k.logn)
        return resp