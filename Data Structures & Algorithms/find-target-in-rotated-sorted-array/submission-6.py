class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) -1
        n = len(nums)
        while l < r:
            mid = (l + r) // 2
            #print(l, r, mid)
            if nums[mid] == target:
                return mid
            
            if nums[mid] < nums[r]:
                r = mid
            else:
                l = mid + 1
            
        pivot = l
        #print(pivot)
        if target >= nums[pivot] and target <= nums[n - 1]:
            l, r = pivot, n - 1
        else:
            l, r = 0, pivot-1 if pivot else 0

        #print(l, r)
        while l < r:
            mid = (l + r) // 2

            if nums[mid] == target:
                return mid
            
            if nums[mid] > target:
                r = mid
            else:
                l = mid + 1
            
        return l if nums[l] == target else -1
        