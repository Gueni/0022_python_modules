"""
Vowel and Consonant Counter
----------------------------
This module demonstrates both iterative and recursive approaches to counting
consonants (non-vowel alphabetic characters) in a string.

Features:
- Counts only alphabetic characters (ignores numbers, symbols, spaces)
- Case-insensitive counting (treats 'a' and 'A' as vowels)
- Excludes vowels from the count
- Two implementations: iterative and recursive
"""

import sys
from typing import Union


def iterative_count(in_str: str) -> int:
    """
    Count consonants (non-vowel alphabetic characters) using iteration.
    
    This function iterates through each character in the string, checks if it's
    alphabetic, and if it's not a vowel, increments the counter.
    
    Args:
        in_str: Input string to analyze
    
    Returns:
        Number of consonants in the string
    
    Time Complexity: O(n) where n is the length of the string
    Space Complexity: O(1) - uses constant extra space
    
    Examples:
        >>> iterative_count("hello")
        3  # 'h', 'l', 'l' are consonants
        >>> iterative_count("aeiou")
        0  # all vowels
        >>> iterative_count("abc123")
        2  # 'b', 'c' are consonants (ignores numbers)
    """
    vowels = "aeiou"
    count = 0
    
    for i in range(len(in_str)):
        # Convert to lowercase for case-insensitive comparison
        char = in_str[i].lower()
        
        # Check if character is alphabetic and not a vowel
        if in_str[i].isalpha() and char not in vowels:
            count += 1
    
    return count


def recursive_count(in_str: str) -> int:
    """
    Count consonants (non-vowel alphabetic characters) using recursion.
    
    This function uses recursion to process the string character by character.
    Base case: empty string returns 0.
    Recursive case: check first character, then process the rest.
    
    Args:
        in_str: Input string to analyze
    
    Returns:
        Number of consonants in the string
    
    Time Complexity: O(n) where n is the length of the string
    Space Complexity: O(n) - due to recursive call stack
    
    Examples:
        >>> recursive_count("hello")
        3  # 'h', 'l', 'l' are consonants
        >>> recursive_count("aeiou")
        0  # all vowels
        >>> recursive_count("abc123")
        2  # 'b', 'c' are consonants (ignores numbers)
    """
    # Base case: empty string
    if in_str == '':
        return 0
    
    vowels = "aeiou"
    
    # Check first character
    first_char = in_str[0].lower()
    remaining = in_str[1:]
    
    if in_str[0].isalpha() and first_char not in vowels:
        # Consonant found: add 1 and recurse on remaining
        return 1 + recursive_count(remaining)
    else:
        # Vowel or non-alphabetic: recurse on remaining
        return recursive_count(remaining)


def count_vowels_iterative(in_str: str) -> int:
    """
    Count vowels in a string using iteration (helper function).
    
    Args:
        in_str: Input string to analyze
    
    Returns:
        Number of vowels in the string
    """
    vowels = "aeiou"
    count = 0
    
    for char in in_str:
        if char.isalpha() and char.lower() in vowels:
            count += 1
    
    return count


def count_characters(in_str: str) -> dict:
    """
    Get comprehensive character statistics for a string.
    
    Args:
        in_str: Input string to analyze
    
    Returns:
        Dictionary with counts of vowels, consonants, and other characters
    """
    vowels = "aeiou"
    stats = {
        'vowels': 0,
        'consonants': 0,
        'digits': 0,
        'other': 0,
        'total': len(in_str)
    }
    
    for char in in_str:
        if char.isalpha():
            if char.lower() in vowels:
                stats['vowels'] += 1
            else:
                stats['consonants'] += 1
        elif char.isdigit():
            stats['digits'] += 1
        else:
            stats['other'] += 1
    
    return stats


def display_character_analysis(in_str: str, label: str = "String") -> None:
    """
    Display detailed character analysis of a string.
    
    Args:
        in_str: String to analyze
        label: Label for the output
    """
    print(f"\n" + "="*70)
    print(f"ANALYSIS: {label}")
    print("="*70)
    print(f"String: {repr(in_str)}")
    print(f"Length: {len(in_str)} characters")
    print("-"*70)
    
    # Get statistics
    stats = count_characters(in_str)
    
    print(f"Vowels:     {stats['vowels']}")
    print(f"Consonants: {stats['consonants']}")
    print(f"Digits:     {stats['digits']}")
    print(f"Other:      {stats['other']}")
    print(f"Total:      {stats['total']}")
    print("-"*70)
    
    # Show results from both implementations
    iterative_result = iterative_count(in_str)
    recursive_result = recursive_count(in_str)
    
    print(f"Iterative consonant count: {iterative_result}")
    print(f"Recursive consonant count: {recursive_result}")
    
    # Verify both implementations give same result
    if iterative_result == recursive_result:
        print(" Both implementations match!")
    else:
        print(" ERROR: Implementations don't match!")


def analyze_special_cases() -> None:
    """
    Test the functions with special cases and edge cases.
    """
    print("\n" + "="*70)
    print("EDGE CASE TESTING")
    print("="*70)
    
    test_cases = [
        ("", "Empty string"),
        ("aeiou", "All vowels"),
        ("AEIOU", "All vowels (uppercase)"),
        ("bcdfg", "All consonants"),
        ("BCDFG", "All consonants (uppercase)"),
        ("12345", "Numbers only"),
        ("!@#$%", "Symbols only"),
        ("hello world", "With spaces"),
        ("a1b2c3", "Mixed alphanumeric"),
        ("Python 3.9", "Mixed with numbers and punctuation"),
        ("The quick brown fox jumps over the lazy dog", "Pangram")
    ]
    
    for test_str, description in test_cases:
        print(f"\n{description}:")
        print(f"  String: {repr(test_str)}")
        print(f"  Iterative: {iterative_count(test_str)}")
        print(f"  Recursive: {recursive_count(test_str)}")
        
        # Test both implementations match
        if iterative_count(test_str) == recursive_count(test_str):
            print(f"   Result: {iterative_count(test_str)} consonants")
        else:
            print("   ERROR: Results don't match!")


def recursive_count_optimized(in_str: str, vowels: str = "aeiou") -> int:
    """
    Optimized recursive count with vowels as parameter.
    
    Args:
        in_str: Input string to analyze
        vowels: String of vowel characters
    
    Returns:
        Number of consonants in the string
    """
    if not in_str:
        return 0
    
    # Get first character
    char = in_str[0]
    
    # Check if it's a consonant
    if char.isalpha() and char.lower() not in vowels:
        return 1 + recursive_count_optimized(in_str[1:], vowels)
    else:
        return recursive_count_optimized(in_str[1:], vowels)


def tail_recursive_count(in_str: str, accumulator: int = 0, vowels: str = "aeiou") -> int:
    """
    Tail-recursive version of consonant counting.
    
    In tail recursion, the recursive call is the last operation.
    This can be optimized by the interpreter (though Python doesn't do tail-call optimization).
    
    Args:
        in_str: Input string to analyze
        accumulator: Running count (used for tail recursion)
        vowels: String of vowel characters
    
    Returns:
        Number of consonants in the string
    """
    if not in_str:
        return accumulator
    
    char = in_str[0]
    new_accumulator = accumulator + (1 if char.isalpha() and char.lower() not in vowels else 0)
    
    return tail_recursive_count(in_str[1:], new_accumulator, vowels)


def compare_vowel_consonant_ratios(in_str: str) -> None:
    """
    Compare vowel and consonant ratios in a string.
    
    Args:
        in_str: Input string to analyze
    """
    print("\n" + "="*70)
    print("VOWEL/CONSONANT RATIO ANALYSIS")
    print("="*70)
    
    vowels = count_vowels_iterative(in_str)
    consonants = iterative_count(in_str)
    total = vowels + consonants
    
    if total == 0:
        print("No alphabetic characters found")
        return
    
    print(f"String: {repr(in_str)}")
    print(f"Vowels: {vowels} ({vowels/total*100:.1f}%)")
    print(f"Consonants: {consonants} ({consonants/total*100:.1f}%)")
    print(f"Total alphabetic: {total}")
    print(f"Vowel/Consonant ratio: {vowels/consonants:.2f}" if consonants > 0 else "V/C: N/A")


def main():
    """
    Main function to run all demonstrations.
    """
    # Original test strings
    in_str1 = "ab efquybzepfiBEZIBCg"
    in_str2 = 'JFfn do685ZCF&&""ÉLQRJNVMORZÀÇÈÀÇÉ!:;ZCzdD'
    
    print("="*70)
    print("CONSONANT COUNTER: ITERATIVE vs RECURSIVE")
    print("="*70)
    
    # Original function calls
    print("\nOriginal test results:")
    print(f"String 1: {repr(in_str1)}")
    print(f"  Iterative count: {iterative_count(in_str1)}")
    print(f"  Recursive count: {recursive_count(in_str1)}")
    print()
    print(f"String 2: {repr(in_str2)}")
    print(f"  Iterative count: {iterative_count(in_str2)}")
    print(f"  Recursive count: {recursive_count(in_str2)}")
    
    # Detailed analysis
    display_character_analysis(in_str1, "String 1")
    display_character_analysis(in_str2, "String 2")
    
    # Vowel/consonant ratio
    compare_vowel_consonant_ratios(in_str1)
    compare_vowel_consonant_ratios(in_str2)
    
    # Edge cases
    analyze_special_cases()
    
    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print("""
    Comparison: Iterative vs Recursive
    ┌──────────────────────────────────────────────────────────────┐
    │ Feature         │ Iterative          │ Recursive             │
    ├──────────────────────────────────────────────────────────────┤
    │ Speed           │ Faster             │ Slower (function      │
    │                 │                    │  call overhead)       │
    │ Memory Usage    │ O(1)               │ O(n) (stack)          │
    │ Code Length     │ Shorter            │ Short but elegant     │
    │ Readability     │ Very readable      │ Clear for small       │
    │                 │                    │  problems             │
    │ Risk            │ Stack overflow     │ Risk for large        │
    │                 │  (not applicable)  │  strings              │
    └──────────────────────────────────────────────────────────────┘
    
    Recommendations:
    • Use iterative version for production code (faster, safer)
    • Use recursive version for learning recursion concepts
    • Recursion is elegant but has overhead
    • Python doesn't optimize tail recursion
    • For very large strings, iterative is better
    """)


if __name__ == "__main__":
    # Increase recursion limit for large strings
    sys.setrecursionlimit(10000)
    main()