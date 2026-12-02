class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        valid_combinations = []

        def backtrack(index: int, current_path: List[int]) -> None:
            current_sum = sum(current_path)
            if current_sum == target:
                valid_combinations.append(current_path[:])
                return
            elif index == len(candidates) or current_sum > target:
                return

            current_path.append(candidates[index])
            backtrack(index + 1, current_path)

            current_path.pop()
            first_different_element = index + 1
            while first_different_element < len(candidates) and candidates[first_different_element] == candidates[index]:
                first_different_element += 1
            backtrack(first_different_element, current_path)
        
        backtrack(0, [])
        return valid_combinations