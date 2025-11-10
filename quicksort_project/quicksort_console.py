"""
QuickSort Implementation in Python
This module demonstrates the QuickSort algorithm with detailed explanations.
"""

def quicksort(arr):
    """
    Sorts an array using the QuickSort algorithm.
    
    Args:
        arr (list): The list to be sorted
    
    Returns:
        list: The sorted list
    """
    # Base case: arrays with 0 or 1 element are already sorted
    if len(arr) <= 1:
        return arr
    
    # Choose the pivot (we'll use the last element)
    pivot = arr[-1]
    
    # Partition the array into elements less than and greater than the pivot
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]
    
    # Recursively sort the partitions and combine the results
    return quicksort(left) + [pivot] + quicksort(right)

def quicksort_inplace(arr, low=0, high=None):
    """
    Sorts an array in-place using the QuickSort algorithm.
    
    Args:
        arr (list): The list to be sorted
        low (int): Starting index
        high (int): Ending index
    """
    if high is None:
        high = len(arr) - 1
        
    if low < high:
        # Partition the array and get the pivot index
        pi = partition(arr, low, high)
        
        # Recursively sort elements before and after partition
        quicksort_inplace(arr, low, pi - 1)
        quicksort_inplace(arr, pi + 1, high)

def partition(arr, low, high):
    """
    Partitions the array around a pivot element.
    
    Args:
        arr (list): The list to be partitioned
        low (int): Starting index
        high (int): Ending index
    
    Returns:
        int: The index of the pivot after partitioning
    """
    # Choose the rightmost element as pivot
    pivot = arr[high]
    
    # Index of smaller element (indicates right position of pivot)
    i = low - 1
    
    for j in range(low, high):
        # If current element is smaller than or equal to pivot
        if arr[j] <= pivot:
            # Increment index of smaller element
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    # Place pivot in correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def demonstrate_quicksort():
    """Demonstrates the QuickSort algorithm with examples."""
    print("=== QuickSort Algorithm Demonstration ===\n")
    
    # Example 1: Simple array
    print("Example 1: Simple array")
    arr1 = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original array: {arr1}")
    sorted_arr1 = quicksort(arr1.copy())
    print(f"Sorted array:   {sorted_arr1}\n")
    
    # Example 2: Array with duplicates
    print("Example 2: Array with duplicates")
    arr2 = [5, 2, 8, 2, 9, 1, 5, 5]
    print(f"Original array: {arr2}")
    sorted_arr2 = quicksort(arr2.copy())
    print(f"Sorted array:   {sorted_arr2}\n")
    
    # Example 3: Reverse sorted array
    print("Example 3: Reverse sorted array")
    arr3 = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    print(f"Original array: {arr3}")
    sorted_arr3 = quicksort(arr3.copy())
    print(f"Sorted array:   {sorted_arr3}\n")
    
    # Example 4: In-place sorting
    print("Example 4: In-place sorting")
    arr4 = [3, 6, 8, 10, 1, 2, 1]
    print(f"Original array: {arr4}")
    quicksort_inplace(arr4)
    print(f"Sorted array:   {arr4}\n")
    
    # Example 5: Already sorted array
    print("Example 5: Already sorted array")
    arr5 = [1, 2, 3, 4, 5, 6, 7]
    print(f"Original array: {arr5}")
    sorted_arr5 = quicksort(arr5.copy())
    print(f"Sorted array:   {sorted_arr5}\n")

def analyze_complexity():
    """Provides analysis of QuickSort's time and space complexity."""
    print("=== QuickSort Complexity Analysis ===\n")
    
    complexity_info = """
Time Complexity:
- Best Case: O(n log n)
  Occurs when the pivot is always the middle element, dividing the array evenly
  
- Average Case: O(n log n)
  Expected performance for randomly ordered arrays
  
- Worst Case: O(n²)
  Occurs when the pivot is always the smallest or largest element
  (e.g., already sorted array with first/last element as pivot)

Space Complexity:
- O(log n) average case
  Due to the recursive call stack
  
- O(n) worst case
  When the recursion depth becomes linear

Why QuickSort is Popular:
1. Efficient average-case performance
2. In-place sorting (minimal extra memory)
3. Cache-efficient due to good locality of reference
4. Easy to implement
    """
    
    print(complexity_info)

def main():
    """Main function to run the QuickSort demonstration."""
    demonstrate_quicksort()
    analyze_complexity()
    
    print("\n=== QuickSort vs Other Algorithms ===")
    comparison = """
Comparison with Other Sorting Algorithms:

QuickSort vs MergeSort:
- QuickSort: Average O(n log n), Worst O(n²), In-place
- MergeSort: Consistent O(n log n), Requires O(n) extra space

QuickSort vs HeapSort:
- QuickSort: Faster average case, simpler implementation
- HeapSort: Guaranteed O(n log n), more consistent performance

QuickSort vs BubbleSort:
- QuickSort: Much more efficient for large datasets
- BubbleSort: O(n²) in all cases, simple but inefficient
    """
    print(comparison)

if __name__ == "__main__":
    main()