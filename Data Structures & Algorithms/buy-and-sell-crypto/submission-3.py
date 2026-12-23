class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #Key insight: Minimize buy price instead of finding optimal difference
        #Motivation: Smaller buy price leads to larger difference between prices
        maxSell = 0
        minBuy = prices[0]


        for price in prices:
            minBuy = min(minBuy, price) 
            maxSell = max(maxSell, price-minBuy) #We get largest sell price by calculating profit to smallest possible current price 

            
        




        return maxSell
        