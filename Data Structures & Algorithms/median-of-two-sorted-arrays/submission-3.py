class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a, b = nums1, nums2
        total = len(a) + len(b)
        half = total // 2

        if len(a) > len(b):
            a, b = b, a
        
        l, r = 0, len(a) - 1

        while True:
            mid_a = (l + r) // 2
            mid_b = half - mid_a - 2

            leftA = a[mid_a] if mid_a >= 0 else float('-inf')
            rightA = a[mid_a + 1] if mid_a < len(a) - 1 else float('inf')
            leftB = b[mid_b] if mid_b >= 0 else float('-inf')
            rightB = b[mid_b + 1] if mid_b < len(b) - 1 else float('inf')

            if leftA <= rightB and leftB <= rightA:
                #print(rightA, rightB, leftA, leftB)
                if total % 2:
                    return min(rightA, rightB)
                
                return (min(rightB, rightA) + max(leftB, leftA))/2
            elif leftA > rightB:
                r = mid_a - 1
            else:
                l = mid_a + 1
        