class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        dic = Counter(words)

        # nsmallest: retorna uma lista com o n menores
        # k -> quantidade | dic -> iteravel (lista, dict, etc) | 
        # key -> criterios customizados
        # o nsmallest percorre as keys, por isso o -dic[w] para acessar o value
        # nao da pra usar o nlargest pois nao da pra fazer -w
        heap = heapq.nsmallest(k, dic, key=lambda w: (-dic[w], w))
    
        return heap