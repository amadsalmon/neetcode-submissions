class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0: return False
        target = total // 2

        memo = {}

        def isPartitionValid(index: int, currentSum: int) -> bool:
            if (index, currentSum) in memo:
                return memo[(index, currentSum)]  
            elif index >= len(nums) or currentSum > target: 
                memo[(index, currentSum)] = False
            elif currentSum == target: 
                memo[(index, currentSum)] = True
            else:
                memo[(index, currentSum)] = (
                    isPartitionValid(index + 1, currentSum) or 
                    isPartitionValid(index + 1, currentSum + nums[index])
                )  
                
            return memo[(index, currentSum)]  

        return isPartitionValid(0, 0)
