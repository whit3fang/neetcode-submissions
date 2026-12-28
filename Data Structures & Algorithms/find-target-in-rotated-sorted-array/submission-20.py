class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        #print(nums)
        while l < r:
            mid = (l + r) // 2
            #print(l,r, mid, nums[mid])
            if nums[mid] == target:
                return mid

            if nums[mid] < nums[r]:
                #print(1)
                if target <= nums[r] and target > nums[mid]:
                    l = mid + 1
                else:
                    r = mid - 1
            else:
                #print(2)
                if target >= nums[l] and target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            
            #print('a->', l,r, mid, nums[mid])
        
        return l if nums[l] == target else -1