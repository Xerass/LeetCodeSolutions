class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        #just keep track of a min and subtract it to current, if current > max replace it
        min_price = float('inf')
        #set max to 0 if every purchase is neg
        max_price = 0
        for price in prices:
           min_price = min(price, min_price)
           max_price = max(price - min_price, max_price)
        
        return max_price
