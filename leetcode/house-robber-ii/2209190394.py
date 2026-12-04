class Solution:
    def rob(self, nums: list[int]) -> int:
        d = {}
        def recur(i, j):
            if i>j:return 0 
            if (i, j) in d:return d[(i, j)]
            t = recur(i+2, j)+nums[i]
            nt = recur(i+1, j)
            d[(i, j)] = max(t, nt)
            return d[(i, j)]
        if len(nums)==1:return nums[0]
        return max(recur(0, len(nums)-2), recur(1, len(nums)-1))