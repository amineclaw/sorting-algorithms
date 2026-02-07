import time

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

if __name__ == "__main__":
    test_list = [3, 6, 8, 10, 1, 2, 1]
    
    start_time = time.perf_counter()
    sorted_list = quicksort(test_list)
    end_time = time.perf_counter()
    
    duration = end_time - start_time
    print(f"Sorted list: {sorted_list}")
    print(f"Execution duration: {duration:.8f} seconds")
