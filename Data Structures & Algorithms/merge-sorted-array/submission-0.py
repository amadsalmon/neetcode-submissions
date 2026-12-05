class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i = m + n - 1 
        i1 = m - 1
        i2 = n - 1

        while i >= 0:
            if (i1 >= 0 and i2 < 0) or ((i1 >= 0 and i2 >= 0) and nums1[i1] >= nums2[i2]):
                nums1[i] = nums1[i1]
                i1 -= 1  
            elif (i1 < 0 and i2 >= 0) or ((i1 >= 0 and i2 >= 0) and nums1[i1] < nums2[i2]):
                nums1[i] = nums2[i2]
                i2 -= 1
            i -= 1

        return
        