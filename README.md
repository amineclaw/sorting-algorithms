# Sorting Algorithms

A collection of sorting algorithms implemented in Python.

## Algorithms

### Quicksort
An efficient divide-and-conquer sorting algorithm.

**Features:**
- Time Complexity: O(n log n) average case
- Space Complexity: O(log n)
- In-place sorting

**Usage:**
```python
from sorting import quicksort

arr = [3, 6, 8, 10, 1, 2, 1]
sorted_arr = quicksort(arr)
print(sorted_arr)  # [1, 1, 2, 3, 6, 8, 10]
```

## Running the Code

```bash
python3 sorting.py
```

## License

MIT License
