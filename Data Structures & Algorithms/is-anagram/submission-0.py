class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        map1 = {}
        map2 = {}
        for st in s:
            map1[st] = map1.get(st, 0) + 1
        for st in t:
            map2[st] = map2.get(st, 0) + 1
        return map1 == map2