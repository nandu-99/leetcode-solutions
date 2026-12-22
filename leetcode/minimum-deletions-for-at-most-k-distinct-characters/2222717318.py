class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        for i in s:
            d[i]= d.get(i, 0)+1 
        sd = sorted(d.values())
        ans = 0
        while len(sd) > k:
            ans += sd.pop(0)
        return ans

