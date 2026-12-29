from functools import lru_cache
import time

@lru_cache(maxsize=None)
def slow_square(n):
    time.sleep(0.1)
    return n * n

start = time.time()
print(slow_square(5), slow_square(5), slow_square(5))
print("seconds:", round(time.time() - start, 2))
print(slow_square.cache_info())
