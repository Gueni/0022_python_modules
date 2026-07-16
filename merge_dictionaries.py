"""
Dictionary Merging Techniques
----------------------------
This module demonstrates various methods to merge two or more dictionaries in Python.
Each method has different characteristics regarding performance, memory usage,
and handling of duplicate keys.

Key Points:
- All methods shown create a new merged dictionary
- In case of duplicate keys, the value from the later dictionary overwrites earlier ones
- The original dictionaries remain unchanged
"""

from collections import ChainMap


# Sample dictionaries with unique keys
dict1 = {'key1': 'val1', 'key2': 'val2', 'key3': 'val3'}
dict2 = {'key4': 'val4', 'key5': 'val5', 'key6': 'val6'}

# Sample dictionaries with overlapping keys (for demonstration)
dict_a = {'a': 1, 'b': 2, 'c': 3}
dict_b = {'b': 20, 'd': 4, 'e': 5}  # 'b' appears in both


def merge_with_iteration(dict1: dict, dict2: dict) -> dict:
    """
    Method 1: Merge by iterating over key-value pairs.
    
    This is the most explicit and readable method. It creates a copy of the
    first dictionary and then adds or updates items from the second.
    
    Args:
        dict1: First dictionary (base)
        dict2: Second dictionary (overwrites values for duplicate keys)
    
    Returns:
        A new merged dictionary
    
    Time Complexity: O(len(dict2))
    Space Complexity: O(len(dict1) + len(dict2))
    
    Example:
        >>> merge_with_iteration({'a': 1}, {'b': 2})
        {'a': 1, 'b': 2}
    """
    merged = dict1.copy()  # Start with a copy of dict1
    for key, value in dict2.items():
        merged[key] = value  # Add or update key-value pairs
    return merged


def merge_with_update(dict1: dict, dict2: dict) -> dict:
    """
    Method 2: Merge using the update() method.
    
    The update() method is built-in and efficient. It modifies the dictionary
    in-place, so we first create a copy to preserve the original.
    
    Args:
        dict1: First dictionary
        dict2: Second dictionary
    
    Returns:
        A new merged dictionary
    
    Note:
        This is similar to Method 1 but uses the built-in method for clarity.
    
    Example:
        >>> merge_with_update({'a': 1}, {'b': 2})
        {'a': 1, 'b': 2}
    """
    merged = dict1.copy()
    merged.update(dict2)  # Update with all items from dict2
    return merged


def merge_with_unpacking(dict1: dict, dict2: dict) -> dict:
    """
    Method 3: Merge using the unpacking operator (**).
    
    This is the most concise Pythonic way to merge dictionaries in Python 3.5+.
    It creates a new dictionary by unpacking both dictionaries.
    
    Args:
        dict1: First dictionary
        dict2: Second dictionary
    
    Returns:
        A new merged dictionary
    
    Note:
        In Python 3.9+, the | operator can also be used: dict1 | dict2
        
    Example:
        >>> merge_with_unpacking({'a': 1}, {'b': 2})
        {'a': 1, 'b': 2}
    """
    return {**dict1, **dict2}  # Unpack both dictionaries into a new one


def merge_with_chainmap(dict1: dict, dict2: dict) -> ChainMap:
    """
    Method 4: Merge using ChainMap from collections.
    
    ChainMap creates a view of multiple dictionaries without copying them.
    It's memory efficient for large dictionaries but slower for lookups.
    
    Args:
        dict1: First dictionary
        dict2: Second dictionary
    
    Returns:
        A ChainMap object that behaves like a merged dictionary
    
    Note:
        ChainMap is not a regular dict, but supports dictionary-like operations.
        It searches keys in order, so dict1 takes precedence over dict2.
        
    Example:
        >>> merge_with_chainmap({'a': 1}, {'a': 2})['a']
        1  # dict1's value takes precedence
    """
    return ChainMap(dict1, dict2)


def merge_with_double_unpack(dict1: dict, dict2: dict) -> dict:
    """
    Method 5: Merge by passing unpacked dict to dict() constructor.
    
    This method uses dict() constructor with keyword arguments format.
    It works because dictionary keys are valid Python identifiers.
    
    Args:
        dict1: First dictionary
        dict2: Second dictionary
    
    Returns:
        A new merged dictionary
    
    Note:
        This method only works when all keys are valid Python identifiers
        (e.g., no spaces, not starting with numbers).
        Less commonly used than the others.
        
    Example:
        >>> merge_with_double_unpack({'a': 1}, {'b': 2})
        {'a': 1, 'b': 2}
    """
    return dict(dict1, **dict2)  # dict2 keys must be valid Python identifiers


def merge_multiple_dictionaries(*dicts: dict) -> dict:
    """
    Merge multiple dictionaries using the unpacking operator.
    
    This function can handle any number of dictionaries, merging them
    from left to right (later dictionaries override earlier ones).
    
    Args:
        *dicts: Variable number of dictionaries to merge
    
    Returns:
        A new dictionary containing all key-value pairs
    
    Example:
        >>> merge_multiple_dictionaries({'a': 1}, {'b': 2}, {'c': 3})
        {'a': 1, 'b': 2, 'c': 3}
        >>> merge_multiple_dictionaries({'a': 1}, {'a': 2}, {'a': 3})
        {'a': 3}  # Last value wins
    """
    result = {}
    for d in dicts:
        result.update(d)  # Update with each dictionary
    return result


def merge_with_union_operator(dict1: dict, dict2: dict) -> dict:
    """
    Method 6: Merge using the union operator (|) - Python 3.9+.
    
    This is the newest and most Pythonic way to merge dictionaries.
    It creates a new dictionary combining both.
    
    Args:
        dict1: First dictionary
        dict2: Second dictionary
    
    Returns:
        A new merged dictionary
    
    Example:
        >>> merge_with_union_operator({'a': 1}, {'b': 2})
        {'a': 1, 'b': 2}
    """
    return dict1 | dict2  # Python 3.9+ feature


def demonstrate_duplicate_key_handling():
    """
    Demonstrate how each method handles duplicate keys.
    """
    print("\n" + "="*50)
    print("DEMONSTRATING DUPLICATE KEY HANDLING")
    print("="*50)
    print(f"dict_a: {dict_a}")
    print(f"dict_b: {dict_b}")
    print(f"Note: Both dictionaries contain key 'b'")
    
    methods = {
        "Iteration": merge_with_iteration,
        "Update": merge_with_update,
        "Unpacking": merge_with_unpacking,
        "ChainMap": merge_with_chainmap,
        "Double Unpack": merge_with_double_unpack,
        "Union (Python 3.9+)": merge_with_union_operator
    }
    
    for name, method in methods.items():
        try:
            result = method(dict_a, dict_b)
            print(f"\n{name}: {result}")
            if isinstance(result, ChainMap):
                # ChainMap doesn't have a __dict__, show as dict
                print(f"  (as dict): {dict(result)}")
        except Exception as e:
            print(f"\n{name}: Error - {e}")


if __name__ == "__main__":
    print("="*50)
    print("DICTIONARY MERGING METHODS COMPARISON")
    print("="*50)
    
    # Test all methods with simple dictionaries
    methods = {
        "Method 1: Iteration": merge_with_iteration,
        "Method 2: Update": merge_with_update,
        "Method 3: Unpacking": merge_with_unpacking,
        "Method 4: ChainMap": merge_with_chainmap,
        "Method 5: Double Unpack": merge_with_double_unpack,
        "Method 6: Union Operator (3.9+)": merge_with_union_operator
    }
    
    for name, method in methods.items():
        try:
            result = method(dict1, dict2)
            print(f"\n{name}:")
            print(f"  Result: {result}")
        except Exception as e:
            print(f"\n{name}: Error - {e}")
    
    # Demonstrate merging multiple dictionaries
    print("\n" + "="*50)
    print("MERGING MULTIPLE DICTIONARIES")
    print("="*50)
    dict3 = {'key7': 'val7', 'key8': 'val8'}
    result = merge_multiple_dictionaries(dict1, dict2, dict3)
    print(f"Three dictionaries merged: {result}")
    
    # Demonstrate duplicate key handling
    demonstrate_duplicate_key_handling()
    
    # Performance Comparison Summary
    print("\n" + "="*50)
    print("METHOD COMPARISON SUMMARY")
    print("="*50)
    print("""
    Method              | Copying | Speed   | Memory  | Python Version
    --------------------|---------|---------|---------|---------------
    Iteration           | Yes     | Medium  | Medium  | All
    Update              | Yes     | Fast    | Medium  | All
    Unpacking           | Yes     | Fast    | Medium  | 3.5+
    ChainMap            | No      | Slow*   | Low     | All
    Double Unpack       | Yes     | Fast    | Medium  | All
    Union (|)           | Yes     | Fast    | Medium  | 3.9+
    
    *ChainMap is slower for lookups but more memory efficient.
    
    RECOMMENDATIONS:
    - For most use cases: Use unpacking (Method 3) or union operator (Method 6)
    - When performance is critical: Use update() (Method 2)
    - For large dictionaries: Use ChainMap (Method 4) to avoid copying
    - For readability: Use unpacking or union operator
    """)