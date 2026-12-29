sales = [100, 110, 105, 120, 130, 125, 140]
window = 3
moving_avg = [sum(sales[i:i + window]) / window for i in range(len(sales) - window + 1)]
print("moving averages:", [round(v, 1) for v in moving_avg])
print("next day forecast:", round(moving_avg[-1], 1))
