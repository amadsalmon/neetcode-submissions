class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        return self.minSubArrayLen_bruteforce(target, nums)
    
    """
    Brute-force, time complexity O(N^2)
    """
    def minSubArrayLen_bruteforce(self, target: int, nums: List[int]) -> int:
        min_len_found = float('inf')

        for i in range(len(nums)):
            subarray_sum = 0
            for j in range(i, len(nums)):
                subarray_sum += nums[j]
                if subarray_sum >= target:
                    min_len_found = min(min_len_found, j - i + 1)
                    break
        
        return min_len_found if min_len_found != float('inf') else 0
