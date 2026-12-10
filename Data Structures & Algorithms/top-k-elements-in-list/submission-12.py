class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        array = [[] for _ in range(len(nums) + 1)]

        for n in nums:
            dic[n] = dic.get(n, 0) + 1

        for key, value in dic.items():
            array[value].append(key)

        resp = []
        for i in range(len(array) - 1, -1, -1):
            for j in range(len(array[i])):
                if array[i] and len(resp) < k:
                    resp.append(array[i][j])
                if len(resp) == k:
                    break

        return resp