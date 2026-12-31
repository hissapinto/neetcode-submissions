class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        dic = Counter(words)
        heap = []

        for w, v in dic.items():
            heapq.heappush(heap, (-v, w))
            # valor (v) negativo pois o heap em python é min heap
            # word (w) para desempate
            # entra no heap invertido (v, w), em vez de (w, v)

        return [heapq.heappop(heap)[1] for _ in range(k)]
        
