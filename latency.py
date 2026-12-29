import time

def predict(x):
    return x * 2

start = time.time()
for i in range(10000):
    predict(i)
elapsed = time.time() - start
print("seconds:", round(elapsed, 4))
print("throughput per second:", int(10000 / elapsed))
print("avg latency ms:", round(elapsed / 10000 * 1000, 4))
