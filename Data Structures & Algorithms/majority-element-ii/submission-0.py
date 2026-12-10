from collections import defaultdict

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        result = set()
        counts = defaultdict(int)
        threshold = int(math.floor(len(nums) / 3))

        for num in nums:
            counts[num] += 1
            if counts[num] > threshold:
                result.add(num)

        return list(result)
