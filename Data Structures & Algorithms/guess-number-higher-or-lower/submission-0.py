# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        found = False
        low, high = 1, n
        while not found:
            mid = (low + high) // 2
            ans = guess(mid)
            if ans == -1:
                # Look lower
                high = mid - 1
            elif ans == 1:
                # Look higher 
                low = mid + 1
            else:
                # Found it!
                found = True
                return mid
        return -1

        