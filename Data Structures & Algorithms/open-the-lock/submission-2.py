from collections import deque
from typing import List

START_POSITION = "0000"


class Solution:
    def turnWheel(self, combination: str, i: int, delta: int) -> str:
        new_digit = str((int(combination[i]) + delta) % 10)
        return combination[:i] + new_digit + combination[i + 1:]

    def openLock(self, deadends: List[str], target: str) -> int:
        visited = set(deadends)
        if START_POSITION in visited:
            return -1
        if target == START_POSITION:
            return 0

        q = deque([(START_POSITION, 0)])
        visited.add(START_POSITION)

        while q:
            popped, count = q.popleft()

            for i in range(4):
                for delta in (1, -1):
                    next_combo = self.turnWheel(popped, i, delta)

                    if next_combo == target:
                        return count + 1

                    if next_combo not in visited:
                        visited.add(next_combo)
                        q.append((next_combo, count + 1))

        return -1
