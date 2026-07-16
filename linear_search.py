"""
Linear Search Algorithm
-----------------------
Linear search (also called sequential search) is the simplest search algorithm.
It sequentially checks each element in the data set until a match is found
or the end of the collection is reached.

Time Complexity: O(n) - where n is the number of elements
Space Complexity: O(1) - uses constant extra space

Use Cases:
- Small or unsorted datasets
- When the data is accessed sequentially
- When simplicity is more important than efficiency
- As a building block for more complex algorithms
"""

from typing import List, Any, Optional, Union
import time
import random


def linear_search(data_set: List[Any], target: Any) -> bool:
    """
    Simple linear search that returns whether the target exists in the dataset.
    
    Args:
        data_set: List of elements to search through
        target: Element to find
    
    Returns:
        True if target is found, False otherwise
    
    Examples:
        >>> linear_search([1, 2, 3, 4, 5], 3)
        True
        >>> linear_search([1, 2, 3, 4, 5], 6)
        False
    """
    for i in range(len(data_set)):
        if data_set[i] == target:
            return True
    return False


def linear_search_index(data_set: List[Any], target: Any) -> Optional[int]:
    """
    Linear search that returns the index of the target if found.
    
    Args:
        data_set: List to search
        target: Element to find
    
    Returns:
        Index of the target, or None if not found
    
    Examples:
        >>> linear_search_index([1, 2, 3, 4, 5], 3)
        2
        >>> linear_search_index([1, 2, 3, 4, 5], 6)
        None
    """
    for i in range(len(data_set)):
        if data_set[i] == target:
            return i
    return None


def linear_search_all(data_set: List[Any], target: Any) -> List[int]:
    """
    Linear search that returns all indices where the target appears.
    
    This is useful when the dataset may contain duplicate values.
    
    Args:
        data_set: List to search
        target: Element to find
    
    Returns:
        List of all indices where target appears, empty list if not found
    
    Examples:
        >>> linear_search_all([1, 2, 3, 2, 4, 2, 5], 2)
        [1, 3, 5]
        >>> linear_search_all([1, 2, 3, 4, 5], 6)
        []
    """
    indices = []
    for i in range(len(data_set)):
        if data_set[i] == target:
            indices.append(i)
    return indices


def linear_search_sentinel(data_set: List[Any], target: Any) -> bool:
    """
    Optimized linear search using a sentinel value.
    
    This avoids the bounds check in each iteration by placing the target
    at the end of the list. Slightly faster for large datasets.
    
    Args:
        data_set: List to search (will be modified)
        target: Element to find
    
    Returns:
        True if found, False otherwise
    
    Note:
        This modifies the original list by appending a sentinel value.
        Make a copy if you need to preserve the original list.
    """
    # Store the last element
    last = data_set[-1]
    
    # Place the target at the end (sentinel)
    data_set[-1] = target
    
    # Search without bounds checking
    i = 0
    while data_set[i] != target:
        i += 1
    
    # Restore the last element
    data_set[-1] = last
    
    # Check if we found the target or the sentinel
    return i < len(data_set) - 1 or data_set[-1] == target


def linear_search_custom_key(data_set: List[Any], target: Any, key_func=None) -> Any:
    """
    Linear search with a custom key function for comparison.
    
    This allows searching based on specific attributes or computed values.
    
    Args:
        data_set: List to search
        target: Target value to compare against
        key_func: Function that extracts a comparison key from each element
                 (default: identity function)
    
    Returns:
        The found element, or None if not found
    
    Examples:
        >>> # Search for a person by age
        >>> people = [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 30}]
        >>> linear_search_custom_key(people, 30, key_func=lambda x: x['age'])
        {'name': 'Bob', 'age': 30}
    """
    if key_func is None:
        key_func = lambda x: x
    
    for item in data_set:
        if key_func(item) == target:
            return item
    return None


def linear_search_with_steps(data_set: List[Any], target: Any, verbose: bool = True) -> tuple:
    """
    Linear search that shows the step-by-step process.
    
    This is useful for educational purposes to understand how the algorithm works.
    
    Args:
        data_set: List to search
        target: Element to find
        verbose: Whether to print steps
    
    Returns:
        Tuple of (found, index, comparisons)
    """
    comparisons = 0
    
    if verbose:
        print(f"Searching for {target} in {data_set}")
        print("-" * 40)
    
    for i in range(len(data_set)):
        comparisons += 1
        if verbose:
            print(f"Step {i+1}: Checking index {i} -> {data_set[i]}")
            
        if data_set[i] == target:
            if verbose:
                print(f"✓ Found {target} at index {i}!")
                print(f"Total comparisons: {comparisons}")
            return True, i, comparisons
        
        if verbose:
            print(f"  {data_set[i]} != {target}, continuing...")
    
    if verbose:
        print(f"✗ {target} not found in the dataset")
        print(f"Total comparisons: {comparisons}")
    
    return False, None, comparisons


def performance_comparison():
    """
    Compare linear search performance with different dataset sizes.
    """
    print("\n" + "="*70)
    print("PERFORMANCE COMPARISON")
    print("="*70)
    
    sizes = [10, 100, 1000, 10000, 100000]
    
    print(f"{'Size':>10} | {'Best Case':>12} | {'Average Case':>14} | {'Worst Case':>14}")
    print("-" * 60)
    
    for size in sizes:
        data = list(range(size))
        
        # Best case: target is first element
        start = time.perf_counter()
        linear_search(data, 0)
        best_time = time.perf_counter() - start
        
        # Average case: target is in the middle
        start = time.perf_counter()
        linear_search(data, size // 2)
        avg_time = time.perf_counter() - start
        
        # Worst case: target is last or not present
        start = time.perf_counter()
        linear_search(data, -1)  # Not in the list
        worst_time = time.perf_counter() - start
        
        print(f"{size:>10} | {best_time*1e6:>10.2f} μs | {avg_time*1e6:>12.2f} μs | {worst_time*1e6:>12.2f} μs")


def search_for_duplicates():
    """
    Demonstrate linear search with duplicate values.
    """
    print("\n" + "="*70)
    print("SEARCHING WITH DUPLICATES")
    print("="*70)
    
    # Dataset with duplicates
    data = [5, 2, 8, 2, 9, 1, 5, 2, 7, 5]
    target = 5
    
    print(f"Dataset: {data}")
    print(f"Searching for: {target}")
    
    # Find first occurrence
    first_index = linear_search_index(data, target)
    print(f"\nFirst occurrence at index: {first_index}")
    
    # Find all occurrences
    all_indices = linear_search_all(data, target)
    print(f"All occurrences at indices: {all_indices}")
    print(f"Total occurrences: {len(all_indices)}")


def search_with_custom_objects():
    """
    Demonstrate linear search with custom objects.
    """
    print("\n" + "="*70)
    print("SEARCHING WITH CUSTOM OBJECTS")
    print("="*70)
    
    class Person:
        def __init__(self, name, age, city):
            self.name = name
            self.age = age
            self.city = city
        
        def __repr__(self):
            return f"Person('{self.name}', {self.age}, '{self.city}')"
    
    # Create a list of people
    people = [
        Person("Alice", 25, "New York"),
        Person("Bob", 30, "San Francisco"),
        Person("Charlie", 35, "Los Angeles"),
        Person("Diana", 28, "Chicago")
    ]
    
    print("People list:")
    for person in people:
        print(f"  {person}")
    
    # Search by age
    target_age = 30
    result = linear_search_custom_key(people, target_age, key_func=lambda p: p.age)
    print(f"\nSearching for age {target_age}:")
    print(f"  Found: {result}")
    
    # Search by city
    target_city = "Los Angeles"
    result = linear_search_custom_key(people, target_city, key_func=lambda p: p.city)
    print(f"\nSearching for city '{target_city}':")
    print(f"  Found: {result}")
    
    # Search by name (using default equality)
    target_name = "Diana"
    result = linear_search_custom_key(people, target_name, key_func=lambda p: p.name)
    print(f"\nSearching for name '{target_name}':")
    print(f"  Found: {result}")
    
    # Search for non-existent value
    result = linear_search_custom_key(people, 100, key_func=lambda p: p.age)
    print(f"\nSearching for age 100:")
    print(f"  Found: {result} (None)")


def linear_search_with_type_checking(data_set: List[Any], target: Any) -> bool:
    """
    Linear search with type checking for better error handling.
    
    Args:
        data_set: List to search
        target: Element to find
    
    Returns:
        True if found, False otherwise
    
    Raises:
        TypeError: If data_set is not a list or target is None
    """
    if not isinstance(data_set, list):
        raise TypeError("data_set must be a list")
    
    if target is None:
        raise ValueError("target cannot be None")
    
    for i, item in enumerate(data_set):
        # Check for None to avoid comparison errors
        if item is None:
            continue
        try:
            if item == target:
                return True
        except TypeError:
            # Skip items that can't be compared
            continue
    
    return False


def main():
    """
    Main function to demonstrate all linear search variations.
    """
    # Original demonstration
    print("="*70)
    print("LINEAR SEARCH DEMONSTRATION")
    print("="*70)
    
    data_set = [1, 2, 5, 66, 94, 52, 36, 55, 8, 9, 63, 0]
    target = 36
    
    print(f"Dataset: {data_set}")
    print(f"Target: {target}")
    print(f"\nSimple search (exists): {linear_search(data_set, target)}")
    
    # Show step-by-step search
    print("\n" + "-"*70)
    found, index, comparisons = linear_search_with_steps(data_set, target)
    print(f"\nResult: {'Found' if found else 'Not found'} at index {index}")
    print(f"Comparisons: {comparisons}")
    
    # Search for non-existent value
    print("\n" + "-"*70)
    target_missing = 100
    print(f"\nSearching for missing value: {target_missing}")
    found, index, comparisons = linear_search_with_steps(data_set, target_missing, verbose=False)
    print(f"Result: {'Found' if found else 'Not found'}")
    print(f"Comparisons: {comparisons} (searched entire list)")
    
    # Other demonstrations
    search_for_duplicates()
    search_with_custom_objects()
    performance_comparison()
    
    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print("""
    Linear Search Characteristics:
    ┌──────────────────────────────────────────────────────────────┐
    │ • Simple and easy to implement                             │
    │ • Works on any dataset (sorted or unsorted)                │
    │ • Time Complexity: O(n)                                    │
    │ • Space Complexity: O(1)                                  │
    │ • Best case: O(1) - target at first position              │
    │ • Worst case: O(n) - target not in list                   │
    │ • Average case: O(n/2) - target in the middle            │
    └──────────────────────────────────────────────────────────────┘
    
    When to use Linear Search:
    • Dataset is small
    • Dataset is unsorted
    • Dataset is being accessed sequentially anyway
    • Simplicity is more important than speed
    • As a fallback for unsorted data
    • When implementing more complex search algorithms
    
    When NOT to use Linear Search:
    • Dataset is large and sorted (use binary search)
    • Frequent searches on the same data (use hash table)
    • Performance is critical
    """
    )


if __name__ == "__main__":
    main()