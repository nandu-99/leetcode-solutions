class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        d = {}
        def recur(i, prev):
            if i==len(s): return 0
            if (i, prev) in d:return d[(i, prev)]
            mini = float('inf')
            if prev=='0' or i==0:
                if s[i]=='0':
                    one = 1+recur(i+1, '1')
                    two = recur(i+1, '0')
                else:
                    one = 1+recur(i+1, '0')
                    two = recur(i+1, '1')
                mini = min(mini, one, two)
            elif prev=='1':
                if s[i]=='0':
                    one = 1+recur(i+1, '1')
                else:
                    one = recur(i+1, '1')
                mini = min(mini, one)
            d[(i, prev)] = mini
            return mini
        return recur(0, -1)
            
