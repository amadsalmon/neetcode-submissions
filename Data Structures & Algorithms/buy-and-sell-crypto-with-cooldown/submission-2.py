class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = [ [-1] * 2 for _ in prices]

        def dp(day: int, can_buy: bool) -> int:
            if day >= len(prices): 
                return 0
            
            if memo[day][int(can_buy)] != -1: 
                return memo[day][int(can_buy)]
            
            if can_buy:
                memo[day][int(can_buy)] = max(
                    -1 * prices[day] + dp(day + 1, False),
                    dp(day + 1, True)
                )
            else:
                memo[day][int(can_buy)] = max(
                    prices[day] + dp(day + 2, True),
                    dp(day + 1, False)
                )
            
            return memo[day][int(can_buy)]
        
        return dp(0, True)