import time

requests = list(range(1000))
batch_size = 100
start = time.time()
results = []
for i in range(0, len(requests), batch_size):
    batch = requests[i:i + batch_size]
    results.extend(x * 2 for x in batch)
elapsed = time.time() - start
print("processed:", len(results))
print("throughput per second:", int(len(results) / elapsed))
