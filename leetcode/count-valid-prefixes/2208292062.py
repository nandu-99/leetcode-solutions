class Solution:
    def countValidPrefixes(self, s: str) -> int:
        ans = 0 
        c0 = 0 
        c1 = 0 
        for i in s:
            if i=='0':
                c0+=1 
            else:
                c1+=1 
            if abs(c1-c0)<=1:
                ans+=1 
        return ans