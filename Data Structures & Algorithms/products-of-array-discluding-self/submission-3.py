class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pSum, sSum, res = [1]*n, [1]*n, [1]*n
        for i in range(1, n):
            res[i] = nums[i-1] * res[i-1]
        
        for i in range(n - 2, -1, -1):
            sSum[i] = nums[i+1]*sSum[i+1]
            res[i] = res[i] * sSum[i]

        #res[n-1] = pSum[n-1]
        # for i in range(n):
        #     res[i] = pSum[i] * sSum[i]
        
        #print('pSum', pSum)
        #print('sSUm', sSum)
        return res
