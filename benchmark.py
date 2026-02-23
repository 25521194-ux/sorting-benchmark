import numpy as np
import time
import pandas as pd
from sorts import quicksort, heapsort, mergesort

results = []

def measure(func, arr):
    a = arr.copy()
    start = time.perf_counter()
    func(a)
    end = time.perf_counter()
    return end - start

for i in range(10):

    arr = np.load(f"data/arr{i}.npy")

    print("dataset", i)

    quick = measure(quicksort, arr.tolist())
    heap = measure(heapsort, arr.tolist())
    merge = measure(mergesort, arr.tolist())

    start = time.perf_counter()
    np.sort(arr)
    numpy_time = time.perf_counter() - start

    results.append({
        "dataset": i,
        "quick": quick,
        "heap": heap,
        "merge": merge,
        "numpy": numpy_time
    })

import pandas as pd
df = pd.DataFrame(results)
df.to_csv("results.csv", index=False)

print(df)