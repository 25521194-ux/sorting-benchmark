import heapq
import random

# ---------------- QUICK SORT ----------------
def quicksort(arr, low=0, high=None):

    if high is None:
        high = len(arr) - 1

    if low >= high:
        return

    p = partition(arr, low, high)

    quicksort(arr, low, p - 1)
    quicksort(arr, p + 1, high)


def partition(arr, low, high):

    # random pivot để tránh worst case
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    pivot = arr[high]

    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


# ---------------- HEAP SORT ----------------
def heapsort(arr):

    heap = []

    for x in arr:
        heapq.heappush(heap, x)

    for i in range(len(arr)):
        arr[i] = heapq.heappop(heap)


# ---------------- MERGE SORT ----------------
def mergesort(arr):

    if len(arr) <= 1:
        return

    mid = len(arr) // 2

    left = arr[:mid]
    right = arr[mid:]

    mergesort(left)
    mergesort(right)

    i = j = k = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1

        k += 1

    while i < len(left):
        arr[k] = left[i]
        i += 1
        k += 1

    while j < len(right):
        arr[k] = right[j]
        j += 1
        k += 1