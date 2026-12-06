class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:                     
        nums.sort()
        all_subsets: List[List[int]] = []

        def getIndexOfNextDifferentNum(idx: int) -> int:
            starting_num = nums[idx]
            while idx < len(nums) and nums[idx] == starting_num:
                idx += 1
            return idx

        def subsets(idx: int, current_subset: List[int]):
            if idx == len(nums):
                all_subsets.append(current_subset[:])
                return
            
            # take it
            current_subset.append(nums[idx])
            subsets(idx + 1, current_subset)

            # Undo and move forward
            current_subset.pop()
            next_idx = getIndexOfNextDifferentNum(idx)
            subsets(next_idx, current_subset)

        subsets(0, [])
        return all_subsets