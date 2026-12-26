class Solution:
    #eduardo
    def maxProfit(self, prices: List[int]) -> int:
    # output highest difference
    # use two pointer
    # calculate profit move right if left pointer is still smaller than right
    # move left if left is larger than right

        max_profit = 0
        l = 0 
        r = 1

        while r < len(prices): #too avoid index error, stops before end of the list
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                max_profit = max(profit, max_profit)
            else:
                l = r
            r+=1
        return max_profit

        

    
            
        


        
