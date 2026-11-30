class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1]*n
        for i in range(1, n):
            res[i] = nums[i-1] * res[i-1]
        
        t = 1
        for i in range(n - 2, -1, -1):
            t = nums[i+1]*t
            res[i] = res[i] * t

        return res
