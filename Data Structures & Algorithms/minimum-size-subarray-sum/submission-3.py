class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # return self.minSubArrayLen_bruteforce(target, nums)
        return self.minSubArrayLen_slidingwindow(target, nums)

    """
    Sliding window 
    Complexity: Time O(N), space O(1)
    """
    def minSubArrayLen_slidingwindow(self, target: int, nums: List[int]) -> int:
        min_len_found = float('inf')
        subarray_sum = 0
        left = 0

        for right in range(len(nums)):
            subarray_sum += nums[right]
            while subarray_sum >= target and left <= right:
                min_len_found = min(min_len_found, right - left + 1)
                subarray_sum -= nums[left]        
                left += 1
        
        return min_len_found if min_len_found != float('inf') else 0

    """
    Brute-force. 
    Complexity: Time O(N^2), space O(1)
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
