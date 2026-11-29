class Solution:
    def countSubstrings(self, s: str) -> int:
        # return self.countSubstrings_topdown(s)
        return self.countSubstrings_efficientO1(s)


    """
    Top-down dynamic programming with memoization - correct but ends up in TLE
    Time: O(N^2)
    Space: O(N^2)
    """ 
    def countSubstrings_topdown(self, s: str) -> int:
        def generateDpMemo() -> dict[tuple[int, int], bool]:
            memo = {}
            for i in range(len(s)):
                memo[(i,i)] = True
                    
            return memo

        memo = generateDpMemo()

        def dp(l: int, r: int) -> bool:
            if (l, r) in memo:
                return memo[(l, r)]
            
            if r - l == 1:
                res = True if s[l] == s[r] else False   
            else:
                res = True if s[l] == s[r] and dp(l + 1, r - 1) else False
            
            memo[(l, r)] = res
            return res

        count = 0
        for l in range(len(s)):
            for r in range(l, len(s)):
                if dp(l , r):
                    count += 1
        return count

    """
    Efficient version, O(1) space
    Time: O(N^2)
    Space: O(1)
    """ 
    def countSubstrings_efficientO1(self, s: str) -> int:
        def expand(left, right):
            count = 0
            while left >= 0 and right < len(s):
                if s[left] == s[right]:
                    count += 1
                else: 
                    break
                left -= 1
                right += 1
            return count

        total = 0
        for center in range(len(s)):
            # Odd-length palindromes
            total += expand(center, center) 
            # Even-length palindromes
            total += expand(center, center + 1) 
        return total
















