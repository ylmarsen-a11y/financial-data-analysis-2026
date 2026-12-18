import numpy as np

prices=np.array([100, 105, 103, 110, 115])

maximum=prices.max()
minimum=prices.min()
average=prices.mean()
total=prices.sum()

increase=prices*1.10
decrease=prices*0.9

filtered_prices=prices[(prices>103)&(prices<=115)]
first_price=prices[0]
third_price=prices[2]
last_price=prices[-1]

print(F"""
Financial Data Analysis
 total:{total} 
 average:{average} 
 minimum:{minimum} 
 maximum:{maximum}
 10% Increase: {increase}
 10% Decrease: {decrease}
 Prices above 103: {filtered_prices},
 x:{prices.ndim},
 shape:{prices.shape},
 total value:{prices.size}
"""

)

print(np.std(prices))

print(np.__version__ )