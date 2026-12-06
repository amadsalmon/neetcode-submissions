class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dictionary = set(wordDict)
        memo = {}

        def word_break(i: int) -> bool:
            if i == len(s):
                return True
            if i in memo: return memo[i]
            
            for j in range(i, len(s)):
                if s[i:j+1] in dictionary:
                    if word_break(j + 1):
                        memo[i] = True
                        return True
            memo[i] = False
            return False
        
        return word_break(0)
