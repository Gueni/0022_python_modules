"""
List Comprehension vs Generator: Memory and Performance Comparison
-----------------------------------------------------------------
This module demonstrates the key differences between list comprehensions
and generators in Python, focusing on memory usage and performance.

Key Concepts:
- Lists store all elements in memory at once
- Generators yield values one at a time, using less memory
- Generators are ideal for large datasets or infinite sequences
"""

import sys
import time
import tracemalloc
from typing import Generator, List


def demonstrate_list_vs_generator():
    """
    Compare memory usage between a list comprehension and a generator.
    
    This function creates a list of 10,000 elements and a generator
    yielding the same values, then compares their memory footprints.
    """
    print("="*70)
    print("LIST vs GENERATOR: MEMORY COMPARISON")
    print("="*70)
    
    # Using classical for loop with list comprehension
    var = [i * 2 for i in range(10000)]
    print(f"List comprehension created: {len(var)} elements")
    
    # Defining generator method
    def gen(n: int) -> Generator[int, None, None]:
        """Generator that yields i*2 for i in range(n)."""
        for i in range(n):
            yield i * 2  # Only yielding the current value and pausing afterward
    
    gen_obj = gen(10000)
    print(f"Generator created with: {len(list(gen_obj))} elements")
    
    # Display memory usage
    print("\n" + "-"*50)
    print("MEMORY USAGE:")
    print(f"List memory (var): {sys.getsizeof(var):,} bytes")
    print(f"Generator memory (gen): {sys.getsizeof(gen_obj):,} bytes")
    
    # Show the difference
    difference = sys.getsizeof(var) - sys.getsizeof(gen_obj)
    print(f"\nMemory saved: {difference:,} bytes ({difference/1024:.2f} KB)")
    print(f"Generator is {sys.getsizeof(var)/sys.getsizeof(gen_obj):.1f}x more memory efficient!")


def peek_at_generator(gen_obj: Generator, n: int = 5):
    """
    Peek at the first n elements of a generator without consuming it completely.
    
    Args:
        gen_obj: Generator object
        n: Number of elements to peek
    """
    print("\n" + "-"*50)
    print(f"PEEKING AT FIRST {n} GENERATOR ELEMENTS:")
    # Get first few items without recreating the generator
    items = []
    try:
        for _ in range(n):
            items.append(next(gen_obj))
    except StopIteration:
        pass
    print(f"First {len(items)} values: {items}")


def compare_speed():
    """
    Compare the execution speed of list comprehension vs generator.
    
    Shows that generators are not necessarily faster, but more memory efficient.
    """
    print("\n" + "="*70)
    print("SPEED COMPARISON")
    print("="*70)
    
    # List comprehension speed test
    start = time.time()
    list_comp = [i * 2 for i in range(1000000)]
    list_time = time.time() - start
    print(f"List comprehension (1,000,000 elements): {list_time:.4f} seconds")
    
    # Generator creation speed test
    def gen_func():
        for i in range(1000000):
            yield i * 2
    
    start = time.time()
    gen_obj = gen_func()
    gen_create_time = time.time() - start
    print(f"Generator creation (1,000,000 elements): {gen_create_time:.4f} seconds")
    
    # Generator iteration speed test (consume all elements)
    start = time.time()
    total = sum(gen_obj)  # Consumes the generator
    gen_iter_time = time.time() - start
    print(f"Generator iteration (1,000,000 elements): {gen_iter_time:.4f} seconds")
    
    print(f"\nList memory: {sys.getsizeof(list_comp):,} bytes")
    print(f"Generator memory: {sys.getsizeof(gen_obj):,} bytes")


def demonstrate_large_dataset():
    """
    Demonstrate the memory advantage of generators with large datasets.
    
    Shows that for large datasets, generators are essential to avoid
    running out of memory.
    """
    print("\n" + "="*70)
    print("LARGE DATASET DEMONSTRATION")
    print("="*70)
    
    # Use tracemalloc to track memory allocation
    tracemalloc.start()
    
    # Create a large list
    print("\nCreating a large list of 10,000,000 integers...")
    start = tracemalloc.take_snapshot()
    large_list = [i * 2 for i in range(10000000)]
    current, peak = tracemalloc.get_traced_memory()
    print(f"List allocated: {current / 1024 / 1024:.2f} MB (peak: {peak / 1024 / 1024:.2f} MB)")
    
    # Clean up to free memory
    del large_list
    tracemalloc.reset_peak()
    
    # Create a large generator
    print("\nCreating a generator for 10,000,000 integers...")
    start = tracemalloc.take_snapshot()
    def large_gen():
        for i in range(10000000):
            yield i * 2
    
    gen_obj = large_gen()
    current, peak = tracemalloc.get_traced_memory()
    print(f"Generator allocated: {current / 1024 / 1024:.2f} MB (peak: {peak / 1024 / 1024:.2f} MB)")
    
    tracemalloc.stop()
    
    # Show the advantage
    print("\n💡 The generator uses almost no memory because it yields values on demand!")


def generator_use_cases():
    """
    Show practical use cases for generators.
    """
    print("\n" + "="*70)
    print("GENERATOR USE CASES")
    print("="*70)
    
    examples = [
        "1. Processing large files line by line",
        "2. Streaming data from APIs or databases",
        "3. Infinite sequences (e.g., Fibonacci numbers)",
        "4. Pipeline processing with multiple stages",
        "5. Memory-efficient data processing"
    ]
    
    for example in examples:
        print(f"  • {example}")
    
    # Example: Fibonacci generator
    def fibonacci():
        """Generate Fibonacci numbers indefinitely."""
        a, b = 0, 1
        while True:
            yield a
            a, b = b, a + b
    
    print("\nExample: First 10 Fibonacci numbers using generator")
    fib = fibonacci()
    fib_numbers = [next(fib) for _ in range(10)]
    print(f"  Fibonacci: {fib_numbers}")
    
    # Example: Reading large file line by line
    print("\nExample: Processing large file line by line (pseudocode)")
    print("""
    def read_large_file(file_path):
        with open(file_path, 'r') as file:
            for line in file:
                yield line.strip()
    
    # Process file line by line without loading entire file into memory
    for line in read_large_file('huge_file.txt'):
        process_line(line)
    """)


def advanced_generator_features():
    """
    Show advanced generator features like send(), throw(), and close().
    """
    print("\n" + "="*70)
    print("ADVANCED GENERATOR FEATURES")
    print("="*70)
    
    def interactive_gen():
        """Generator that receives values via send() and throws exceptions."""
        try:
            while True:
                value = yield
                print(f"Received: {value}")
        except GeneratorExit:
            print("Generator closed")
        except Exception as e:
            print(f"Exception: {e}")
    
    gen = interactive_gen()
    next(gen)  # Start the generator
    
    # Send values to the generator
    gen.send(10)
    gen.send(20)
    gen.send(30)
    
    # Close the generator
    gen.close()
    
    print("\nGenerator features:")
    print("  • .send(value): Send a value to the generator")
    print("  • .throw(exception): Throw an exception into the generator")
    print("  • .close(): Close the generator")
    print("  • next(): Get next value (same as .send(None))")


if __name__ == "__main__":
    # Main demonstration
    demonstrate_list_vs_generator()
    
    # Show speed comparison
    compare_speed()
    
    # Show large dataset memory usage
    demonstrate_large_dataset()
    
    # Show generator use cases
    generator_use_cases()
    
    # Advanced features
    advanced_generator_features()
    
    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print("""
    ┌─────────────────────┬──────────────────┬─────────────────────┐
    │      Feature        │      List        │     Generator       │
    ├─────────────────────┼──────────────────┼─────────────────────┤
    │ Memory Usage        │ High             │ Low (on-demand)     │
    │ Access              │ Random (index)   │ Sequential only     │
    │ Reusable            │ Yes              │ No (once consumed)  │
    │ Speed               │ Fast             │ Slower (creation)   │
    │ Use When            │ Need all data    │ Processing large    │
    │                     │ multiple times   │ datasets            │
    │                     │ Random access    │ Infinite sequences  │
    └─────────────────────┴──────────────────┴─────────────────────┘
    
    """)