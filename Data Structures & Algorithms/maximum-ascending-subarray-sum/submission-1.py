class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        # return self.maxAscendingSum_bruteforce(nums)
        return self.maxAscendingSum_optimal(nums)

    """Time complexity: O(N^2). Space complexity: O(1)"""
    def maxAscendingSum_bruteforce(self, nums: List[int]) -> int:
        max_sum = 0

        for i in range(len(nums)):
            current_sum = 0
            last_added = -1
            for j in range(i, len(nums)):
                if nums[j] > last_added:
                    current_sum += nums[j]
                    last_added = nums[j]
                else:
                    break
            
            if current_sum > max_sum:
                max_sum = current_sum
        
        return max_sum

    """Time complexity: O(N). Space complexity: O(1)"""
    def maxAscendingSum_optimal(self, nums: List[int]) -> int:
        max_sum, running_sum, last_added = 0, 0, -1

        for n in nums:
            running_sum = running_sum + n if n > last_added else n
            last_added = n
            max_sum = max(max_sum, running_sum)
        
        return max_sum
