class Solution:
    def minimumBuckets(self, s: str) -> int:
        if "HHH" in s or s[:2]=="HH" or s[-2:]=="HH" or s=="H":
            return -1
        c = 0 
        for i in range(len(s)):
            if s[i]=="H":
                c+=1 
        j = 0 
        while j<len(s):
            if s[j]=="H":
                k = s[j+1:j+3] 
                if k==".H":
                    c-=1 
                    j+=2 
            j+=1 
        return c
        