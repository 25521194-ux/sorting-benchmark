import numpy as np
import os

N = 200000

os.makedirs("data", exist_ok=True)

arr = np.sort(np.random.random(N))
np.save("data/arr0.npy", arr)

arr = np.sort(np.random.randint(0, 10**7, N))[::-1]
np.save("data/arr1.npy", arr)

for i in range(2,5):
    arr = np.random.random(N)
    np.save(f"data/arr{i}.npy", arr)

for i in range(5,10):
    arr = np.random.randint(0, 10**7, N)
    np.save(f"data/arr{i}.npy", arr)

print("data generated")