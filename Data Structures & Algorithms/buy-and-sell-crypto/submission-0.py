class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        b_p = prices[0]
        max_profit = 0
        for i in range(1,len(prices)):
            s_p = prices[i]
            if s_p <= b_p:
                b_p = s_p
            else:
                p = s_p - b_p
                max_profit =max(max_profit,p)
        return max_profit

