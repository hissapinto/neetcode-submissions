class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        dic = defaultdict(int)

        for w in words:
            dic[w] += 1

        dic = sorted(dic.items(), key=lambda o: (-o[1], o[0]))
        # ordena pelo v o[1] e desempate pelo k o[0] -> retorna lista de tuplas

        return [w for w, _ in dic[:k]]
        # desembrulha a tupla em w e _