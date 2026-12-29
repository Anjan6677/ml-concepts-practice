import statistics

values = [10, 11, 10, 12, 11, 10, 50, 11, 12]
mean = statistics.mean(values)
stdev = statistics.pstdev(values)
for v in values:
    z = (v - mean) / stdev
    print(v, "z=", round(z, 2), "ANOMALY" if abs(z) > 2 else "")






