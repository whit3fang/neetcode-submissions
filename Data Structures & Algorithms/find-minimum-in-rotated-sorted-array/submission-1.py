class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        l, r = 0, n - 1
        val = float('inf')
        while l < r:
            mid = (l + r) // 2
            val = min(val, nums[mid])
            if (nums[l] < nums[mid] and nums[l] < nums[r]) or (nums[l] > nums[mid] and nums[mid] < nums[r]):
                r = mid
            else:
                l = mid + 1
        
        return  min(val, nums[l])
        