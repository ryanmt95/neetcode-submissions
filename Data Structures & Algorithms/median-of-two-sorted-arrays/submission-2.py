class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        k = (len(nums1) + len(nums2)+1)//2
        isOdd = (len(nums1) + len(nums2)) % 2 == 1

        p1, p2 = 0, 0
        median = None

        for _ in range(k):
            num1 = nums1[p1] if p1 < len(nums1) else float('inf')
            num2 = nums2[p2] if p2 < len(nums2) else float('inf')
            if num1 < num2:
                median = nums1[p1]
                p1 += 1
            
            else:
                median = nums2[p2]
                p2 += 1
        
        if isOdd:
            return median
        
        median2 = None
        if p1 == len(nums1):
            median2 = nums2[p2]
        elif p2 == len(nums2):
            median2 = nums1[p1]
        else:
            median2 = nums1[p1] if nums1[p1] < nums2[p2] else nums2[p2]

        return (median + median2) / 2