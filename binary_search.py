"""
Binary Search: Find Closest Element
-----------------------------------
This module implements a binary search algorithm that finds the element in a sorted array
that is closest to a given target value. It efficiently narrows down the search space
by repeatedly dividing it in half.

Time Complexity: O(log n) where n is the length of the array
Space Complexity: O(1) - uses constant extra space
"""


def binary_search_closest(arr: list, target: int) -> int:
    """
    Find the element in a sorted array that is closest to the target value.
    
    The algorithm maintains a 'closest' variable that tracks the best match found
    so far. During each iteration, it compares the middle element with the target
    and updates 'closest' if the middle element is closer than the previous best.
    
    Args:
        arr (list): A sorted list of comparable elements (integers, floats, etc.)
        target (int): The target value to find the closest match for
        
    Returns:
        int: The element in the array that is closest to the target value
        
    Examples:
        >>> binary_search_closest([1, 3, 5, 7, 9], 6)
        5
        >>> binary_search_closest([1, 3, 5, 7, 9], 10)
        9
        >>> binary_search_closest([1, 3, 5, 7, 9], 0)
        1
        >>> binary_search_closest([1, 2, 3, 4, 5], 3)
        3
        
    Note:
        If two elements are equally close to the target, this implementation
        returns the first one encountered during the search, which may not
        necessarily be the leftmost or rightmost tie-breaker.
    """
    # Initialize search boundaries
    left = 0
    right = len(arr) - 1
    closest = None  # Track the closest value found so far
    
    # Continue searching while there's a valid range
    while left <= right:
        # Calculate middle index
        mid = (left + right) // 2
        
        # Update closest if mid element is closer than previous best
        if closest is None or abs(arr[mid] - target) < abs(closest - target):
            closest = arr[mid]
        
        # Standard binary search logic to narrow the search space
        if arr[mid] < target:
            # Target is in the right half
            left = mid + 1
        elif arr[mid] > target:
            # Target is in the left half
            right = mid - 1
        else:
            # Perfect match found - this is always the closest
            return arr[mid]
    
    # Return the closest value found
    return closest


def binary_search_closest_improved(arr: list, target: int) -> int:
    """
    Alternative implementation that finds the closest element using the insertion point.
    
    This approach finds where the target would be inserted and checks the
    surrounding elements to find the closest match. This can be more efficient
    in some cases as it doesn't need to track a 'closest' variable during the search.
    
    Args:
        arr (list): A sorted list of elements
        target (int): The target value to find the closest match for
        
    Returns:
        int: The element closest to the target
        
    Note:
        This is an alternative implementation that's more efficient for tie-breaking
        but requires the array to be sorted.
    """
    # Handle empty array case
    if not arr:
        raise ValueError("Array cannot be empty")
    
    # Binary search to find insertion point
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] < target:
            left = mid + 1
        elif arr[mid] > target:
            right = mid - 1
        else:
            # Perfect match found
            return arr[mid]
    
    # After the loop, left is the insertion point
    # Check if we're at the boundaries
    if left == 0:
        return arr[0]
    if left == len(arr):
        return arr[-1]
    
    # Compare the elements on both sides of the insertion point
    left_val = arr[left - 1]
    right_val = arr[left]
    
    # Return the closer value
    if abs(left_val - target) <= abs(right_val - target):
        return left_val
    else:
        return right_val


if __name__ == "__main__":
    # Test cases
    arr = [1, 3, 5, 7, 9]
    
    print("Testing binary_search_closest:")
    print(f"Array: {arr}")
    print(f"Target 6: {binary_search_closest(arr, 6)}")  # Output: 5
    print(f"Target 4: {binary_search_closest(arr, 4)}")  # Output: 3 or 5
    print(f"Target 8: {binary_search_closest(arr, 8)}")  # Output: 7 or 9
    print(f"Target 0: {binary_search_closest(arr, 0)}")  # Output: 1
    print(f"Target 10: {binary_search_closest(arr, 10)}")  # Output: 9
    print(f"Target 5: {binary_search_closest(arr, 5)}")  # Output: 5 (exact match)
    
    print("\nTesting binary_search_closest_improved:")
    print(f"Target 6: {binary_search_closest_improved(arr, 6)}")  # Output: 5
    print(f"Target 4: {binary_search_closest_improved(arr, 4)}")  # Output: 3 or 5
    print(f"Target 8: {binary_search_closest_improved(arr, 8)}")  # Output: 7 or 9
    
    # Additional test cases
    print("\nAdditional test cases:")
    print(f"Single element [5], target 3: {binary_search_closest([5], 3)}")  # Output: 5
    print(f"Array with negative numbers [-5, -2, 0, 3, 7], target -1: {binary_search_closest([-5, -2, 0, 3, 7], -1)}")  # Output: 0