class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #Find maximum alternating sum
        maxSell = 0
        for p in range(len(prices)-1):
            i = 1
            while (p+i <= len(prices)-1):
                if (prices[p+i] > prices[p]):
                    best = prices[p+i] - prices[p] 
        
                    maxSell = max(best, maxSell)
                i+=1

            
        




        return maxSell
        