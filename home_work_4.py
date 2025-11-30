import random
import timeit

def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def tim_sort(arr):
    return sorted(arr)

sizes = [1000, 5000, 10000]

def generate_data(n):
    return [
        random.sample(range(n), n),
        list(range(n)),
        list(range(n, 0, -1))
    ]

def test_algorithms():
    results = {}
    for size in sizes:
        datasets = generate_data(size)
        results[size] = {"insertion": [], "merge": [], "timsort": []}
        for data in datasets:
            t1 = timeit.timeit(lambda: insertion_sort(data), number=1)
            results[size]["insertion"].append(t1)
            t2 = timeit.timeit(lambda: merge_sort(data), number=1)
            results[size]["merge"].append(t2)
            t3 = timeit.timeit(lambda: tim_sort(data), number=1)
            results[size]["timsort"].append(t3)
    return results

results = test_algorithms()
print(results)
