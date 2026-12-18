class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()
        n = len(nums)
        #print(nums)
        for i in range(n):
            # if nums[i] == 0:
            #     print('_' * 10)
            #     print('i->', nums[i])
            #     print(nums)
            if n - i < 2:
                break
            if i != 0 and nums[i] == nums[i-1]:
                continue
            l = i + 1
            r = n - 1

            while l < r:
                
                # if r != n - 1 and l != i and (nums[r] == nums[r+1]) and (nums[l] == nums[l-1]):
                #     l += 1
                #     r -= 1
                #     print('0')
                #     continue

                s = nums[i] + nums[l] + nums[r]

                if s == 0:
                    res.add((nums[i], nums[l], nums[r]))
                    l += 1
                    r -= 1
                    #print('1')
                elif s < 0:
                    l += 1
                    #print('2')
                else:
                    r -= 1
                    #print('3')

        
        return list(res)
        