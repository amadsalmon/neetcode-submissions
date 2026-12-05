class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 1: return 1
        
        a = 1
        b = 1
        c = a + b

        for i in range(n-1):
            c = a + b
            a = b
            b = c
            i += 1

        return c
