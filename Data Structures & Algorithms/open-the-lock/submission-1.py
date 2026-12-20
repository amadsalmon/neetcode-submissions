from collections import deque

START_POSITION = "0000"
class Solution:
    def incrementCombinationAtIndex(self, combination: str, i: int) -> str:
        if i >= len(combination): return ""

        pre = combination[:i]
        post = combination[i + 1:]
        new = ""

        if combination[i] == "9":
            new = "0"
        else:
            new = str(int(combination[i]) + 1)

        return pre + new + post

    def decrementCombinationAtIndex(self, combination: str, i: int) -> str:
        if i >= len(combination): return ""

        pre = combination[:i]
        post = combination[i + 1:]
        new = ""

        if combination[i] == "0":
            new = "9"
        else:
            new = str(int(combination[i]) - 1)

        return pre + new + post

    def openLock(self, deadends: List[str], target: str) -> int:
        minimum_turn_count = float("inf")
        visited = set(deadends)

        if START_POSITION in visited: return -1

        q = deque()
        q.append((START_POSITION, 0))
        visited.add(START_POSITION)

        while q:
            popped, count = q.popleft()
            
            for i in range(4):
                new_combination_inc = self.incrementCombinationAtIndex(popped, i)
                new_combination_dec = self.decrementCombinationAtIndex(popped, i)

                if new_combination_inc == target: return count + 1
                if new_combination_dec == target: return count + 1

                if new_combination_inc not in visited:
                    q.append((new_combination_inc, count + 1))
                    visited.add(new_combination_inc)
                
                if new_combination_dec not in visited:
                    q.append((new_combination_dec, count + 1))
                    visited.add(new_combination_dec)
            
        return minimum_turn_count if minimum_turn_count != float("inf") else -1
