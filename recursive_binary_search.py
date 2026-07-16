"""
Recursive Binary Search
------------------------
This module implements binary search using recursion - a divide-and-conquer algorithm
that efficiently finds a target value in a sorted array.

Time Complexity: O(log n) - where n is the number of elements
Space Complexity: O(log n) - due to recursive call stack
"""

from typing import List, Any, Optional, Tuple
import random
import time
import sys


def recursive_binary_search(data_set: List[Any], target: Any, 
                           low: int, high: int) -> bool:
    """
    Recursive binary search to find a target in a sorted list.
    
    The algorithm works by:
    1. Finding the middle element
    2. If target equals middle, return True
    3. If target is less than middle, search left half
    4. If target is greater than middle, search right half
    
    Args:
        data_set: Sorted list to search in
        target: Element to find
        low: Lower bound index (inclusive)
        high: Upper bound index (inclusive)
    
    Returns:
        True if target is found, False otherwise
    
    Examples:
        >>> data = [1, 5, 6, 7, 9, 10, 15]
        >>> recursive_binary_search(data, 9, 0, len(data)-1)
        True
        >>> recursive_binary_search(data, 3, 0, len(data)-1)
        False
    """
    # Base case: target not found
    if low > high:
        return False
    
    # Calculate middle index
    mid = (low + high) // 2
    
    # Check if target is at middle
    if target == data_set[mid]:
        return True
    # Search left half
    elif target < data_set[mid]:
        return recursive_binary_search(data_set, target, low, mid - 1)
    # Search right half
    else:
        return recursive_binary_search(data_set, target, mid + 1, high)


def recursive_binary_search_index(data_set: List[Any], target: Any,
                                 low: int, high: int) -> Optional[int]:
    """
    Recursive binary search that returns the index of the target.
    
    Args:
        data_set: Sorted list
        target: Element to find
        low: Lower bound
        high: Upper bound
    
    Returns:
        Index of target if found, None otherwise
    
    Examples:
        >>> data = [1, 5, 6, 7, 9, 10, 15]
        >>> recursive_binary_search_index(data, 9, 0, len(data)-1)
        4
        >>> recursive_binary_search_index(data, 3, 0, len(data)-1)
        None
    """
    if low > high:
        return None
    
    mid = (low + high) // 2
    
    if target == data_set[mid]:
        return mid
    elif target < data_set[mid]:
        return recursive_binary_search_index(data_set, target, low, mid - 1)
    else:
        return recursive_binary_search_index(data_set, target, mid + 1, high)


def recursive_binary_search_closest(data_set: List[Any], target: Any,
                                   low: int, high: int, 
                                   closest: Optional[Any] = None) -> Any:
    """
    Recursive binary search that finds the closest value to the target.
    
    This is useful when the exact target is not in the list.
    
    Args:
        data_set: Sorted list
        target: Element to find closest to
        low: Lower bound
        high: Upper bound
        closest: Current closest value (used internally)
    
    Returns:
        The closest value to target in the list
    
    Examples:
        >>> data = [1, 5, 6, 7, 9, 10, 15]
        >>> recursive_binary_search_closest(data, 8, 0, len(data)-1)
        9
        >>> recursive_binary_search_closest(data, 3, 0, len(data)-1)
        5
    """
    if low > high:
        return closest
    
    mid = (low + high) // 2
    mid_val = data_set[mid]
    
    # Update closest if current is closer
    if closest is None or abs(mid_val - target) < abs(closest - target):
        closest = mid_val
    
    if target == mid_val:
        return mid_val
    elif target < mid_val:
        return recursive_binary_search_closest(data_set, target, low, mid - 1, closest)
    else:
        return recursive_binary_search_closest(data_set, target, mid + 1, high, closest)


def recursive_binary_search_range(data_set: List[Any], target: Any,
                                 low: int, high: int) -> Tuple[int, int]:
    """
    Find the range (first and last occurrence) of a target in a sorted list
    with duplicate values.
    
    Args:
        data_set: Sorted list (may contain duplicates)
        target: Element to find
        low: Lower bound
        high: Upper bound
    
    Returns:
        Tuple of (first_index, last_index) if found, (-1, -1) if not found
    
    Examples:
        >>> data = [1, 2, 2, 2, 3, 4, 5]
        >>> recursive_binary_search_range(data, 2, 0, len(data)-1)
        (1, 3)
        >>> recursive_binary_search_range(data, 6, 0, len(data)-1)
        (-1, -1)
    """
    # Find first occurrence
    def find_first(arr: List[Any], target: Any, low: int, high: int) -> int:
        if low > high:
            return -1
        mid = (low + high) // 2
        if target == arr[mid]:
            # Check if this is the first occurrence
            if mid == 0 or arr[mid - 1] != target:
                return mid
            else:
                return find_first(arr, target, low, mid - 1)
        elif target < arr[mid]:
            return find_first(arr, target, low, mid - 1)
        else:
            return find_first(arr, target, mid + 1, high)
    
    # Find last occurrence
    def find_last(arr: List[Any], target: Any, low: int, high: int) -> int:
        if low > high:
            return -1
        mid = (low + high) // 2
        if target == arr[mid]:
            # Check if this is the last occurrence
            if mid == len(arr) - 1 or arr[mid + 1] != target:
                return mid
            else:
                return find_last(arr, target, mid + 1, high)
        elif target < arr[mid]:
            return find_last(arr, target, low, mid - 1)
        else:
            return find_last(arr, target, mid + 1, high)
    
    first = find_first(data_set, target, low, high)
    if first == -1:
        return (-1, -1)
    last = find_last(data_set, target, low, high)
    return (first, last)


def binary_search_iterative(data_set: List[Any], target: Any) -> bool:
    """
    Iterative version of binary search for comparison.
    
    Args:
        data_set: Sorted list
        target: Element to find
    
    Returns:
        True if found, False otherwise
    
    Examples:
        >>> data = [1, 5, 6, 7, 9, 10, 15]
        >>> binary_search_iterative(data, 9)
        True
    """
    low = 0
    high = len(data_set) - 1
    
    while low <= high:
        mid = (low + high) // 2
        
        if data_set[mid] == target:
            return True
        elif data_set[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    
    return False


def binary_search_with_steps(data_set: List[Any], target: Any,
                             low: int, high: int, step: int = 0) -> Tuple[bool, int]:
    """
    Binary search that counts the number of steps/recursive calls.
    Useful for understanding the algorithm's efficiency.
    
    Args:
        data_set: Sorted list
        target: Element to find
        low: Lower bound
        high: Upper bound
        step: Current step count (used internally)
    
    Returns:
        Tuple of (found, steps)
    
    Examples:
        >>> data = [1, 5, 6, 7, 9, 10, 15]
        >>> binary_search_with_steps(data, 9, 0, len(data)-1)
        (True, 2)
    """
    if low > high:
        return (False, step)
    
    step += 1
    mid = (low + high) // 2
    
    # Print debugging information
    print(f"Step {step}: low={low}, high={high}, mid={mid}, value={data_set[mid]}")
    
    if target == data_set[mid]:
        return (True, step)
    elif target < data_set[mid]:
        return binary_search_with_steps(data_set, target, low, mid - 1, step)
    else:
        return binary_search_with_steps(data_set, target, mid + 1, high, step)


def performance_comparison():
    """
    Compare the performance of recursive vs iterative binary search.
    """
    print("\n" + "="*70)
    print("PERFORMANCE COMPARISON")
    print("="*70)
    
    sizes = [10, 100, 1000, 10000, 100000, 1000000]
    
    print(f"{'Size':>10} | {'Recursive (μs)':>15} | {'Iterative (μs)':>15} | {'Recursive Steps':>15}")
    print("-"*70)
    
    for size in sizes:
        # Create sorted list
        data = list(range(size))
        
        # Test with target in the middle
        target = size // 2
        
        # Measure recursive version
        start = time.perf_counter()
        result_recursive = recursive_binary_search(data, target, 0, size - 1)
        rec_time = (time.perf_counter() - start) * 1e6
        
        # Measure iterative version
        start = time.perf_counter()
        result_iterative = binary_search_iterative(data, target)
        iter_time = (time.perf_counter() - start) * 1e6
        
        # Count recursive steps
        _, steps = binary_search_with_steps(data, target, 0, size - 1)
        
        print(f"{size:>10} | {rec_time:>15.2f} | {iter_time:>15.2f} | {steps:>15}")
    
    print("\nNote: Recursive version has overhead from function calls but similar complexity.")
    print(f"Maximum recursion depth: {sys.getrecursionlimit()}")


def demonstrate_search():
    """
    Demonstrate binary search with various examples.
    """
    print("\n" + "="*70)
    print("BINARY SEARCH DEMONSTRATION")
    print("="*70)
    
    # Example 1: Simple search
    data = [1, 5, 6, 7, 9, 10, 15]
    target = 9
    
    print(f"Example 1: Search in {data}")
    print(f"Target: {target}")
    
    # Regular search
    result = recursive_binary_search(data, target, 0, len(data)-1)
    print(f"Found: {result}")
    
    # Find index
    index = recursive_binary_search_index(data, target, 0, len(data)-1)
    print(f"Index: {index}")
    
    # With steps
    found, steps = binary_search_with_steps(data, target, 0, len(data)-1)
    print(f"Steps needed: {steps}")
    
    # Example 2: Target not in list
    print(f"\nExample 2: Target not in list")
    target = 3
    result = recursive_binary_search(data, target, 0, len(data)-1)
    print(f"Target {target} found: {result}")
    
    # Example 3: Closest value
    print(f"\nExample 3: Find closest to target")
    target = 8
    closest = recursive_binary_search_closest(data, target, 0, len(data)-1)
    print(f"Closest value to {target}: {closest}")
    
    # Example 4: Duplicate values
    print(f"\nExample 4: Duplicate values")
    data_with_dups = [1, 2, 2, 2, 3, 4, 5, 5, 6]
    target = 2
    first, last = recursive_binary_search_range(data_with_dups, target, 0, len(data_with_dups)-1)
    print(f"Data: {data_with_dups}")
    print(f"Target: {target}")
    print(f"Range: first={first}, last={last}")
    print(f"Count: {last - first + 1 if first != -1 else 0}")


def visualize_binary_search():
    """
    Visualize the binary search process on a small dataset.
    """
    print("\n" + "="*70)
    print("VISUALIZING BINARY SEARCH")
    print("="*70)
    
    data = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    target = 13
    
    print(f"Searching for {target} in: {data}")
    print("-"*50)
    
    def search_visual(data, target, low, high, depth=0):
        if low > high:
            print("  " * depth + f"✗ Target not found!")
            return False
        
        mid = (low + high) // 2
        indent = "  " * depth
        
        print(f"{indent}Search range: [{low}:{high}]")
        print(f"{indent}  Mid index: {mid} (value: {data[mid]})")
        
        if target == data[mid]:
            print(f"{indent}  ✓ Found {target} at index {mid}!")
            return True
        elif target < data[mid]:
            print(f"{indent}  → Target < {data[mid]}, searching left half")
            return search_visual(data, target, low, mid-1, depth+1)
        else:
            print(f"{indent}  → Target > {data[mid]}, searching right half")
            return search_visual(data, target, mid+1, high, depth+1)
    
    search_visual(data, target, 0, len(data)-1)
    
    # Show the search tree
    print("\nSearch Tree:")
    print("  " + str(data))
    print("  " + "  " * 5 + "|")
    print("  " + "  " * 5 + "[7, 9, 11, 13, 15, 17, 19]")
    print("  " + "  " * 8 + "|")
    print("  " + "  " * 8 + "[13, 15, 17, 19]")
    print("  " + "  " * 11 + "|")
    print("  " + "  " * 11 + "[13]")
    print("  " + "  " * 14 + "✓")


def main():
    """
    Main function to run all demonstrations.
    """
    print("="*70)
    print("RECURSIVE BINARY SEARCH")
    print("="*70)
    
    # Original example
    data_set = [1, 5, 6, 7, 9, 10, 15]
    target = 9
    
    print(f"Dataset: {data_set}")
    print(f"Target: {target}")
    print(f"Result: {recursive_binary_search(data_set, target, 0, len(data_set)-1)}")
    print("="*70)
    
    # Run demonstrations
    demonstrate_search()
    visualize_binary_search()
    performance_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print("""
    Binary Search Characteristics:
    ┌──────────────────────────────────────────────────────────────┐
    │ • Requires a SORTED array                                    │
    │ • Time Complexity: O(log n)                                  │
    │ • Space Complexity: O(log n) for recursion, O(1) iterative   │
    │ • Uses divide-and-conquer strategy                           │
    │ • Much faster than linear search for large datasets          │
    │ • Recursive version is more elegant but uses more memory     │
    │ • Iterative version is more memory efficient                 │
    └──────────────────────────────────────────────────────────────┘
    
    When to use Recursive Binary Search:
    • When you need elegance and simplicity
    • When the array is not too large (avoid stack overflow)
    • When you need to find not just existence but also range
    • In functional programming contexts
    
    When to use Iterative Binary Search:
    • When memory is a concern
    • When the dataset is very large
    • When performance is critical
    • In production code where recursion depth might be an issue
    
    Key Insight: The recursive version reduces the problem size by half
    at each step, making it extremely efficient for large datasets.
    """)


if __name__ == "__main__":
    main()