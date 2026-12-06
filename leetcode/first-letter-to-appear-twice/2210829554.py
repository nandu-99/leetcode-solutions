class Solution:
    def repeatedCharacter(self, s: str) -> str:
        d = {}
        for i in s:
            if i in d:
                return i 
            d[i] = d.get(i, 0)+1 