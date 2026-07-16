"""
OrderedDict and Unpacking Demonstration
----------------------------------------
This module demonstrates the behavior of OrderedDict and tuple/list unpacking in Python.

Key Concepts:
- OrderedDict maintains insertion order
- Nested loops with OrderedDict assignment
- Dictionary unpacking
- Tuple/List unpacking
"""

from collections import OrderedDict
from typing import List, Dict, Any, Tuple


def demonstrate_ordered_dict():
    """
    Demonstrate OrderedDict behavior with nested loops.
    
    Shows how OrderedDict preserves insertion order and how
    nested loops affect dictionary values.
    """
    print("="*70)
    print("ORDEREDDICT DEMONSTRATION")
    print("="*70)
    
    # Create keys and values
    keys = ['a', 'b', 'c']
    vals = [1, 2, 3]
    
    # Create OrderedDict
    od = OrderedDict()
    
    print(f"Keys: {keys}")
    print(f"Values: {vals}")
    print("-"*50)
    
    # Nested loop assignment
    print("Nested loop assignment:")
    for key in keys:
        for val in vals:
            od[key] = val
            print(f"  od['{key}'] = {val}")
    
    print(f"\nFinal OrderedDict: {od}")
    print(f"As dict: {dict(od)}")
    
    # Demonstrate insertion order
    print("\nInsertion order preserved:")
    for key, value in od.items():
        print(f"  {key}: {value}")


def demonstrate_ordered_dict_comparison():
    """
    Compare OrderedDict with regular dict and different initialization methods.
    """
    print("\n" + "="*70)
    print("ORDEREDDICT COMPARISON")
    print("="*70)
    
    keys = ['a', 'b', 'c']
    vals = [1, 2, 3]
    
    # Method 1: Using zip (correct way)
    od1 = OrderedDict(zip(keys, vals))
    print(f"Method 1 (zip): {od1}")
    
    # Method 2: Using comprehension (maintains order in Python 3.7+)
    od2 = OrderedDict({k: v for k, v in zip(keys, vals)})
    print(f"Method 2 (comprehension): {od2}")
    
    # Method 3: Manual assignment (shows the nested loop issue)
    od3 = OrderedDict()
    for i, key in enumerate(keys):
        od3[key] = vals[i]
    print(f"Method 3 (manual): {od3}")
    
    # Method 4: The nested loop approach (from original code)
    od4 = OrderedDict()
    for key in keys:
        for val in vals:
            od4[key] = val
    print(f"Method 4 (nested loop): {od4}")
    
    print("\nNote: Method 4 is inefficient and results in all keys having the last value.")
    print("This is because the inner loop overwrites the same key multiple times.")


def demonstrate_proper_mapping():
    """
    Demonstrate the correct way to map two lists using zip.
    """
    print("\n" + "="*70)
    print("PROPER MAPPING DEMONSTRATION")
    print("="*70)
    
    keys = ['a', 'b', 'c']
    vals = [1, 2, 3]
    
    # Correct method using zip
    correct_mapping = dict(zip(keys, vals))
    print(f"Keys: {keys}")
    print(f"Values: {vals}")
    print(f"Correct mapping: {correct_mapping}")
    
    # Alternative with OrderedDict
    ordered_mapping = OrderedDict(zip(keys, vals))
    print(f"Ordered mapping: {ordered_mapping}")
    
    # Using dict comprehension
    comp_mapping = {k: v for k, v in zip(keys, vals)}
    print(f"Comprehension: {comp_mapping}")
    
    # Manual assignment (correct way)
    manual_mapping = {}
    for i in range(len(keys)):
        manual_mapping[keys[i]] = vals[i]
    print(f"Manual mapping: {manual_mapping}")
    
    # Show the difference
    print("\nWhy the nested loop approach is incorrect:")
    print("  for key in keys:      # Outer loop: key = 'a', then 'b', then 'c'")
    print("      for val in vals:  # Inner loop: val = 1, then 2, then 3")
    print("          od[key] = val # Overwrites the same key 3 times")
    print("  Final result: all keys have the value 3")
    print()
    print("Correct approach:")
    print("  for key, val in zip(keys, vals):")
    print("      od[key] = val    # Each key gets its corresponding value")
    print("  Final result: {'a': 1, 'b': 2, 'c': 3}")


def demonstrate_unpacking():
    """
    Demonstrate tuple and list unpacking in Python.
    """
    print("\n" + "="*70)
    print("UNPACKING DEMONSTRATION")
    print("="*70)
    
    # Basic list unpacking
    my_list = [1, 2, 3, 4, 5]
    print(f"Original list: {my_list}")
    
    # Unpack all elements
    one, two, three, four, five = my_list
    print(f"Unpacked variables:")
    print(f"  one: {one}, two: {two}, three: {three}, four: {four}, five: {five}")
    
    # Tuple unpacking
    my_tuple = (10, 20, 30)
    print(f"\nTuple: {my_tuple}")
    a, b, c = my_tuple
    print(f"Unpacked: a={a}, b={b}, c={c}")
    
    # Unpacking with star operator (Python 3.5+)
    numbers = [1, 2, 3, 4, 5, 6, 7]
    print(f"\nList: {numbers}")
    first, second, *rest = numbers
    print(f"first: {first}, second: {second}, rest: {rest}")
    
    first, *middle, last = numbers
    print(f"first: {first}, middle: {middle}, last: {last}")
    
    # Swapping variables using unpacking
    x, y = 5, 10
    print(f"\nBefore swap: x={x}, y={y}")
    x, y = y, x
    print(f"After swap: x={x}, y={y}")
    
    # Unpacking in loops
    pairs = [(1, 'one'), (2, 'two'), (3, 'three')]
    print(f"\nLoop unpacking:")
    for number, word in pairs:
        print(f"  {number} -> {word}")
    
    # Unpacking with dictionaries
    person = {'name': 'Alice', 'age': 30, 'city': 'New York'}
    print(f"\nDictionary unpacking:")
    print(f"  Keys: {person.keys()}")
    print(f"  Values: {person.values()}")
    
    # Unpacking using items()
    for key, value in person.items():
        print(f"  {key}: {value}")
    
    # Multiple assignment from list
    values = [100, 200, 300]
    p, q, r = values
    print(f"\nMultiple assignment: p={p}, q={q}, r={r}")


def demonstrate_unpacking_edge_cases():
    """
    Demonstrate edge cases and best practices for unpacking.
    """
    print("\n" + "="*70)
    print("UNPACKING EDGE CASES")
    print("="*70)
    
    # Handle mismatched lengths
    print("Mismatched lengths:")
    
    # Too many values (will raise ValueError)
    short_list = [1, 2]
    long_list = [1, 2, 3, 4]
    
    try:
        a, b = long_list
        print(f"  a={a}, b={b}")
    except ValueError as e:
        print(f"  Error: {e}")
    
    # Use star operator for variable length
    print("\nHandling variable length:")
    a, *b, c = long_list
    print(f"  a={a}, b={b}, c={c}")
    
    # Using underscore for unused values
    print("\nUsing underscore for unused values:")
    values = [10, 20, 30, 40, 50]
    first, _, third, _, last = values
    print(f"  first={first}, third={third}, last={last}")
    
    # Unpacking nested structures
    print("\nNested unpacking:")
    nested = [(1, 2), (3, 4), (5, 6)]
    for (a, b) in nested:
        print(f"  a={a}, b={b}")
    
    # Multiple assignment in one line
    print("\nMultiple assignment:")
    a = b = c = 0
    print(f"  a={a}, b={b}, c={c}")
    
    # Swap with different types
    a, b = "hello", [1, 2, 3]
    print(f"\nBefore swap: a='{a}', b={b}")
    a, b = b, a
    print(f"After swap: a={a}, b='{b}'")


def compare_ordered_dict_versions():
    """
    Compare OrderedDict behavior across Python versions.
    """
    print("\n" + "="*70)
    print("ORDEREDDICT VERSION COMPARISON")
    print("="*70)
    
    # In Python 3.7+, regular dict preserves insertion order
    # but OrderedDict still provides additional methods
    
    regular_dict = {}
    ordered_dict = OrderedDict()
    
    items = [('a', 1), ('b', 2), ('c', 3), ('d', 4)]
    
    print("Insertion order:")
    for key, value in items:
        regular_dict[key] = value
        ordered_dict[key] = value
        print(f"  Inserted: {key}: {value}")
    
    print(f"\nRegular dict: {regular_dict}")
    print(f"OrderedDict: {ordered_dict}")
    
    print("\nAdditional OrderedDict methods:")
    print("  .popitem(last=True/False) - removes and returns last/first item")
    print("  .move_to_end(key, last=True/False) - moves key to end/beginning")
    
    # Demonstrate move_to_end
    ordered_dict.move_to_end('a')
    print(f"\nAfter move_to_end('a'): {ordered_dict}")
    
    ordered_dict.move_to_end('b', last=False)
    print(f"After move_to_end('b', last=False): {ordered_dict}")


def main():
    """
    Main function to run all demonstrations.
    """
    demonstrate_ordered_dict()
    demonstrate_ordered_dict_comparison()
    demonstrate_proper_mapping()
    demonstrate_unpacking()
    demonstrate_unpacking_edge_cases()
    compare_ordered_dict_versions()
    
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print("""
    OrderedDict Summary:
    - Maintains insertion order (like dict in Python 3.7+)
    - Provides additional methods (popitem, move_to_end)
    - Useful when order matters for comparison or serialization
    
    Unpacking Summary:
    - Unpacks iterables into variables: a, b, c = [1, 2, 3]
    - Use * for variable-length: first, *rest = [1, 2, 3, 4]
    - Use _ for unused values: first, _, _ = [1, 2, 3]
    - Great for swapping: a, b = b, a
    
    Key Takeaway:
    - Use zip() to combine two lists: dict(zip(keys, values))
    - Avoid nested loops when you want a 1:1 mapping
    - Unpacking is powerful but be careful with lengths
    """)


if __name__ == "__main__":
    main()