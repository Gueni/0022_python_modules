"""
Set Operations Demonstration
----------------------------
This module demonstrates the properties and operations of Python sets.
Sets are unordered collections of unique elements, useful for:
- Removing duplicates
- Membership testing
- Mathematical set operations (union, intersection, difference, etc.)
- Fast lookup operations (O(1) average time complexity)
"""


def demonstrate_set_basics():
    """
    Demonstrate basic set operations and properties.
    """
    print("="*70)
    print("SET BASICS DEMONSTRATION")
    print("="*70)
    
    # Creating a set and adding elements
    myset = set()
    myset.add("on")
    myset.add("off")
    myset.add(1)
    myset.add(2)
    
    print(f"Set contents: {myset}")
    print(f"Set size: {len(myset)}")
    print(f"Type: {type(myset)}")
    
    # Demonstrate set properties
    print("\nSet Properties:")
    print(f"- Unordered: Elements are not stored in any particular order")
    print(f"- Unique: Each element appears only once")
    print(f"- Heterogeneous: Can contain different data types (strings, integers, etc.)")
    print(f"- Mutable: Can be modified after creation")
    
    # Demonstrate element types
    print("\nElement types in the set:")
    for element in myset:
        print(f"  {element} (type: {type(element).__name__})")


def demonstrate_set_operations():
    """
    Demonstrate common set operations.
    """
    print("\n" + "="*70)
    print("SET OPERATIONS")
    print("="*70)
    
    # Create two sets for demonstration
    set_a = {1, 2, 3, 4, 5}
    set_b = {4, 5, 6, 7, 8}
    
    print(f"Set A: {set_a}")
    print(f"Set B: {set_b}")
    print("-"*50)
    
    # Basic operations
    print("Union (A ∪ B):", set_a.union(set_b))
    print("Union (A | B):", set_a | set_b)
    
    print("Intersection (A ∩ B):", set_a.intersection(set_b))
    print("Intersection (A & B):", set_a & set_b)
    
    print("Difference (A - B):", set_a.difference(set_b))
    print("Difference (A - B):", set_a - set_b)
    
    print("Symmetric Difference (A Δ B):", set_a.symmetric_difference(set_b))
    print("Symmetric Difference (A ^ B):", set_a ^ set_b)
    
    # Subset and superset
    print("\nSubset and Superset:")
    set_c = {1, 2, 3}
    print(f"Set C: {set_c}")
    print(f"Is C subset of A? {set_c.issubset(set_a)}")
    print(f"Is C <= A? {set_c <= set_a}")
    print(f"Is A superset of C? {set_a.issuperset(set_c)}")
    print(f"Is A >= C? {set_a >= set_c}")
    
    # Disjoint sets
    set_d = {9, 10, 11}
    print(f"\nSet D: {set_d}")
    print(f"Is A disjoint from D? {set_a.isdisjoint(set_d)}")
    print(f"Is C disjoint from D? {set_c.isdisjoint(set_d)}")


def demonstrate_set_modifications():
    """
    Demonstrate methods to modify sets.
    """
    print("\n" + "="*70)
    print("SET MODIFICATIONS")
    print("="*70)
    
    # Create a base set
    myset = {1, 2, 3, 4, 5}
    print(f"Initial set: {myset}")
    print("-"*50)
    
    # Adding elements
    myset.add(6)
    print(f"After add(6): {myset}")
    
    myset.add(3)  # Adding existing element has no effect
    print(f"After add(3) (existing): {myset}")
    
    # Adding multiple elements
    myset.update([7, 8, 9])
    print(f"After update([7,8,9]): {myset}")
    
    myset.update({10, 11}, [12, 13])
    print(f"After update({10,11}, [12,13]): {myset}")
    
    # Removing elements
    myset.remove(13)
    print(f"After remove(13): {myset}")
    
    # discard() doesn't raise error if element not found
    myset.discard(100)  # No error
    print(f"After discard(100) (not in set): {myset}")
    
    # pop() removes and returns an arbitrary element
    popped = myset.pop()
    print(f"After pop() (removed: {popped}): {myset}")
    
    # clear() removes all elements
    myset.clear()
    print(f"After clear(): {myset}")


def demonstrate_set_comprehensions():
    """
    Demonstrate set comprehensions for creating sets.
    """
    print("\n" + "="*70)
    print("SET COMPREHENSIONS")
    print("="*70)
    
    # Basic set comprehension
    squares = {x**2 for x in range(10)}
    print(f"Squares of 0-9: {squares}")
    
    # Conditional set comprehension
    even_squares = {x**2 for x in range(10) if x % 2 == 0}
    print(f"Even squares: {even_squares}")
    
    # Set from list with duplicate removal
    numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
    unique_numbers = {x for x in numbers}
    print(f"Original list: {numbers}")
    print(f"Unique numbers: {unique_numbers}")
    
    # Set comprehension with string manipulation
    words = ["hello", "world", "python", "set", "comprehension"]
    first_letters = {word[0] for word in words}
    print(f"Words: {words}")
    print(f"First letters: {first_letters}")


def demonstrate_frozen_set():
    """
    Demonstrate frozen sets (immutable sets).
    """
    print("\n" + "="*70)
    print("FROZEN SETS")
    print("="*70)
    
    # Create a frozen set
    frozenset_a = frozenset([1, 2, 3, 4, 5])
    print(f"Frozen set A: {frozenset_a}")
    print(f"Type: {type(frozenset_a)}")
    print(f"Is it immutable? Yes, cannot add or remove elements")
    
    # Frozen sets can be used as dictionary keys
    config = {
        frozenset([1, 2, 3]): "Configuration A",
        frozenset([4, 5, 6]): "Configuration B"
    }
    print(f"\nUsing frozen sets as dictionary keys:")
    for key, value in config.items():
        print(f"  {key}: {value}")
    
    # Operations on frozen sets (return new frozen sets)
    frozenset_b = frozenset([3, 4, 5, 6, 7])
    print(f"\nFrozen set B: {frozenset_b}")
    print(f"Union: {frozenset_a | frozenset_b}")
    print(f"Intersection: {frozenset_a & frozenset_b}")
    print(f"Difference: {frozenset_a - frozenset_b}")


def demonstrate_practical_applications():
    """
    Demonstrate practical applications of sets.
    """
    print("\n" + "="*70)
    print("PRACTICAL APPLICATIONS OF SETS")
    print("="*70)
    
    # 1. Finding unique items
    print("1. Removing duplicates:")
    items = ["apple", "banana", "apple", "orange", "banana", "grape"]
    unique_items = set(items)
    print(f"  Original list: {items}")
    print(f"  Unique items: {unique_items}")
    print(f"  Duplicates removed: {len(items) - len(unique_items)}")
    
    # 2. Finding common elements between lists
    print("\n2. Finding common elements:")
    list1 = [1, 2, 3, 4, 5, 6]
    list2 = [4, 5, 6, 7, 8, 9]
    common = set(list1) & set(list2)
    print(f"  List 1: {list1}")
    print(f"  List 2: {list2}")
    print(f"  Common elements: {common}")
    
    # 3. Finding differences between lists
    print("\n3. Finding differences:")
    only_in_list1 = set(list1) - set(list2)
    only_in_list2 = set(list2) - set(list1)
    print(f"  Only in list 1: {only_in_list1}")
    print(f"  Only in list 2: {only_in_list2}")
    
    # 4. Membership testing (fast)
    print("\n4. Fast membership testing:")
    large_set = set(range(1000000))
    test_value = 999999
    import time
    start = time.perf_counter()
    result = test_value in large_set
    time_taken = (time.perf_counter() - start) * 1e6
    print(f"  Testing {test_value} in set of 1,000,000 elements")
    print(f"  Result: {result}")
    print(f"  Time: {time_taken:.2f} microseconds (O(1))")
    
    # 5. Vowel counting
    print("\n5. Counting vowels in text:")
    text = "The quick brown fox jumps over the lazy dog"
    vowels = set("aeiou")
    text_vowels = {char for char in text.lower() if char in vowels}
    print(f"  Text: {text}")
    print(f"  Unique vowels: {text_vowels}")
    print(f"  Vowel count: {len(text_vowels)}")


def compare_set_with_list():
    """
    Compare performance of sets vs lists for membership testing.
    """
    print("\n" + "="*70)
    print("SET vs LIST PERFORMANCE COMPARISON")
    print("="*70)
    
    import time
    import random
    
    sizes = [100, 1000, 10000, 100000]
    
    print(f"{'Size':>10} | {'List Time (μs)':>15} | {'Set Time (μs)':>15} | {'Speed Up':>12}")
    print("-"*70)
    
    for size in sizes:
        # Create data
        data_list = list(range(size))
        data_set = set(data_list)
        
        # Test value (usually not in the collection)
        test_value = size + 1
        
        # Test list membership
        start = time.perf_counter()
        list_result = test_value in data_list
        list_time = (time.perf_counter() - start) * 1e6
        
        # Test set membership
        start = time.perf_counter()
        set_result = test_value in data_set
        set_time = (time.perf_counter() - start) * 1e6
        
        speed_up = list_time / set_time if set_time > 0 else 0
        
        print(f"{size:>10} | {list_time:>15.2f} | {set_time:>15.2f} | {speed_up:>12.1f}x")
    
    print("\nNote: Sets are much faster for membership testing (O(1) vs O(n))")
    print("However, lists preserve order and allow indexing.")


def main():
    """
    Main function to run all demonstrations.
    """
    # Original demonstration
    myset = set()
    myset.add("on")
    myset.add("off")
    myset.add(1)
    myset.add(2)
    
    print("="*70)
    print("SIMPLE SET DEMONSTRATION")
    print("="*70)
    print(f"Set: {myset}")
    print("="*70)
    
    # Run all demonstrations
    demonstrate_set_basics()
    demonstrate_set_operations()
    demonstrate_set_modifications()
    demonstrate_set_comprehensions()
    demonstrate_frozen_set()
    demonstrate_practical_applications()
    compare_set_with_list()
    
    # Final summary
    print("\n" + "="*70)
    print("SUMMARY: WHEN TO USE SETS")
    print("="*70)
    print("""
    Use Sets when you need:
    ┌─────────────────────────────────────────────────────────────┐
    │ 1. UNIQUE ELEMENTS                                          │
    │    - Remove duplicates from a collection                    │
    │    - Ensure all elements are distinct                       │
    │                                                             │
    │ 2. FAST MEMBERSHIP TESTING                                  │
    │    - Check if an element exists (O(1) average)              │
    │    - Much faster than lists for large collections           │
    │                                                             │
    │ 3. MATHEMATICAL SET OPERATIONS                              │
    │    - Union, intersection, difference, symmetric difference  │
    │    - Subset and superset testing                            │
    │                                                             │
    │ 4. ORDER DOES NOT MATTER                                    │
    │    - When element order is irrelevant                       │
    │    - When you only care about presence/absence              │
    │                                                             │
    │ 5. ELEMENT COMPARISON                                       │
    │    - Compare two collections for common/different elements  │
    └─────────────────────────────────────────────────────────────┘
    
    Key Characteristics:
    - Unordered (no indexing)
    - Unique elements (no duplicates)
    - Mutable (can add/remove)
    - Hashable elements required (list cannot be in set)
    - Fast operations (O(1) average)
    """)


if __name__ == "__main__":
    main()