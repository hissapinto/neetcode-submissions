class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals: return []

        intervals.sort(key=lambda i: i[0]) # ordena pela inicio
        resp = [intervals[0]]

        for start, end in intervals[1:]:
            last_end = resp[-1][1] # -1 pega o último item da lista

            if last_end >= start:
                resp[-1][1] = max(resp[-1][1], end)
            else: 
                resp.append([start, end])

        return resp
