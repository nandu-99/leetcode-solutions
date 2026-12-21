import sys 
sys.setrecursionlimit(10**6)

class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        # n = len(nums)
        # d = {}
        # def recur(i, prev):
        #     if i==n:return 1 
        #     if (i, prev) in d:return d[(i, prev)]
        #     ans = 0 
        #     for curr in (prev-1, prev, prev+1):
        #         if 1<=curr<=nums[i]:
        #             ans+=recur(i+1, curr)
        #     d[(i, prev)] = ans%(10**9+7)
        #     return d[(i, prev)]
        # ans = 0 
        # for i in range(1, nums[0]+1):
        #     ans+=recur(1, i)
        # return ans%(10**9+7)

        n = len(nums)
        d = {}
        for i in range(1, nums[0]+1):
            d[i] = 1 

        for i in range(1, len(nums)):
            nd = {}
            for prev in d:
                for curr in (prev-1, prev, prev+1):
                    if 1<=curr<=nums[i]:
                        nd[curr] = (nd.get(curr, 0)+d[prev])%(10**9+7)
            d = nd 
        return sum(d.values())%(10**9+7)
            