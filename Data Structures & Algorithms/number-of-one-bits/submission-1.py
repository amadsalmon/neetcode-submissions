class Solution:
    def hammingWeight(self, n: int) -> int:
        #return self.hammingWeight_builtin(n)
        return self.hammingWeight_bitshift(n)

    def hammingWeight_builtin(self, n: int) -> int:
        return bin(n).count('1')
    
    def hammingWeight_bitshift(self, n: int) -> int:
        count = 0
        while n:
            if n & 1: count += 1
            n >>= 1
        return count