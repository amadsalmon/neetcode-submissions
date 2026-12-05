from collections import defaultdict

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sums = []
        running_sum = 0
        for i, n in enumerate(nums):
            running_sum += n
            prefix_sums.append(running_sum)
        
        total = 0
        memo = defaultdict(int)

        for p in prefix_sums:
            if p == k:
                total += 1
            if (p - k) in memo:
                total += memo[p - k]
            memo[p] += 1

        return total

