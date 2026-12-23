class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #Key insight: Find cheapest buy day and most expensive sell day. 
        #Motivation: Smallest buy day and largest sell day gives largest difference or profit
        maxSell = 0
        minBuy = prices[0]


        for price in prices:
            minBuy = min(minBuy, price)
            maxSell = max(maxSell, price-minBuy)

            
        




        return maxSell
        