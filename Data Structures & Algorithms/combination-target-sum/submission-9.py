class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        """
        [2,5,6,9]
        target: 9
        """

        all_combinations = []

        def backtrack(index: int, current_combination: List[int]):
            current_sum = sum(current_combination)
            if current_sum == target:
                all_combinations.append(current_combination[:])
                return
            elif index >= len(nums) or current_sum > target:
                return
            
            current_combination.append(nums[index])
            backtrack(index, current_combination)
            
            current_combination.pop()
            backtrack(index + 1, current_combination)
        
        backtrack(0, [])
        return all_combinations


