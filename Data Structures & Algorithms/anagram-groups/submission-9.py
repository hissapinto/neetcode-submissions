class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dt = defaultdict(list)

        for s in strs:
            key = [0] * 26

            # contabiliza qtd de letras
            for c in s:
                key[ord(c) - ord("a")] += 1
                
            dt[tuple(key)].append(s)
            # python não aceita list como chave,
            # tem que transformar em tuple (imutavel)

        return [v for _, v in dt.items()]

