class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        diS = Counter(list(s))
        diT = Counter(list(t))

        return diS == diT