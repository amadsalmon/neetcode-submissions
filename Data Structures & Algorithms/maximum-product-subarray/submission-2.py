class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        return self.maxProduct_kadane(nums)

    """Time O(N), space O(1)"""
    def maxProduct_kadane(self, nums: List[int]) -> int:
        max_product_found = float('-inf')
        currentMin, currentMax = 1, 1
        
        for n in nums:
            if n == 0:
                currentMin, currentMax = 1, 1
            
            tmp = n * currentMin
            currentMin = min(n, n * currentMax, tmp)
            currentMax = max(n, n * currentMax, tmp)
            max_product_found = max(max_product_found, currentMax)

        return max_product_found
    
    """Time O(N^2), space O(1)"""
    def maxProduct_brute(self, nums: List[int]) -> int:
        max_product_found = float('-inf')
        
        for i in range(len(nums)):
            current_product = 1
            for j in range(i, len(nums)):
                current_product *= nums[j]
                max_product_found = max(current_product, max_product_found) 
        
        return max_product_found
                



            

