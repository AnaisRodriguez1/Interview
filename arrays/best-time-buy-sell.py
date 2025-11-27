from typing import List

prices = [7,1,5,3,6,4]

def maxProfit(prices: List[int]) -> int:
    profit=0
    min,max=prices[0],prices[0]

    for price in prices:
        if price < min:
            min = price
            max = price
        elif price>max:
            max=price
            if(profit < max - min):
                profit=max-min
    return profit      

print(maxProfit(prices))