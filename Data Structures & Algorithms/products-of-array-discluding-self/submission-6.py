class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]
        n = len(nums)
        mult = 1
        for i in range(1, n):
            mult *= nums[i-1]
            res.append(mult)
        
        mult = 1
        for i in range(n-2, -1, -1):
            mult *= nums[i+1]
            res[i] = mult * res[i]
            #print(nums[i], res[i], mult)

        return res
        