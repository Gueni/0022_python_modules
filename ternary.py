def max_items_with_3_balls(iterations):
    """
    Calculate the maximum number of items that can be tested with 3 balls
    and a given number of iterations using a balanced ternary approach.
    
    For 3 balls, the maximum N follows the formula:
    N = (3^i - 1) / 2  for i iterations
    
    Where:
    
    - i = number of iterations (tests)
    - 3 is the number of possible outcomes per test (left, right, balanced)
    - We subtract 1 because we need to account for the "all balanced" case
    
    Args:
        iterations (int): Number of iterations/tests available
        
    Returns:
        int: Maximum number of items that can be tested
    """
    if iterations < 0:
        return 0
    return (3 ** iterations - 1) // 2


def find_iterations_for_n(N):
    """
    Find the minimum number of iterations needed to test N items with 3 balls.
    
    Args:
        N (int): Number of items to test
        
    Returns:
        int: Minimum iterations needed
    """
    if N <= 0:
        return 0
    
    iterations = 0
    while max_items_with_3_balls(iterations) < N:
        iterations += 1
    return iterations


def balanced_ternary_search(items, target_index, iterations):
    """
    Simulate a balanced ternary search with 3 balls.
    
    This represents the decision tree where each test splits items into 3 groups:
    - Left group
    - Right group  
    - Balanced (middle) group
    
    Args:
        items (list): List of items to search through
        target_index (int): Index of the target item (for simulation)
        iterations (int): Number of iterations available
        
    Returns:
        tuple: (found, iterations_used, path_description)
    """
    if not items:
        return False, 0, "No items to search"
    
    if iterations <= 0:
        return False, 0, "No iterations available"
    
    if len(items) == 1:
        return True, 0, f"Found item at index {target_index}"
    
    # Split into 3 groups as evenly as possible
    n = len(items)
    group_size = n // 3
    remainder = n % 3
    
    # Distribute remainder to make groups as balanced as possible
    # Left: group_size + (1 if remainder > 0 else 0)
    # Middle: group_size + (1 if remainder > 1 else 0)
    # Right: group_size + (1 if remainder > 2 else 0) - but remainder is 0, 1, or 2
    
    left_size = group_size + (1 if remainder > 0 else 0)
    remainder -= 1 if remainder > 0 else 0
    middle_size = group_size + (1 if remainder > 0 else 0)
    remainder -= 1 if remainder > 0 else 0
    right_size = group_size + (1 if remainder > 0 else 0)
    
    left_items = items[:left_size]
    middle_items = items[left_size:left_size + middle_size]
    right_items = items[left_size + middle_size:]
    
    # Determine which group the target is in
    if target_index < left_size:
        group = "left"
        new_items = left_items
        new_target = target_index
    elif target_index < left_size + middle_size:
        group = "balanced"
        new_items = middle_items
        new_target = target_index - left_size
    else:
        group = "right"
        new_items = right_items
        new_target = target_index - left_size - middle_size
    
    # Recurse with one less iteration
    found, used, path = balanced_ternary_search(new_items, new_target, iterations - 1)
    
    return found, used + 1, f"{group} -> {path}"


def solve_ball_problem(max_balls=3, max_iterations=None, max_N=None):
    """
    Main solver for the ball problem.
    
    Args:
        max_balls (int): Number of balls available (default: 3)
        max_iterations (int): Maximum iterations allowed
        max_N (int): Maximum N to consider
        
    Returns:
        dict: Results including max_N, iterations needed, etc.
    """
    results = {
        "max_balls": max_balls,
        "max_iterations": max_iterations,
        "max_N": max_N,
        "calculated_max_N": None,
        "iterations_needed": None,
        "is_solvable": False
    }
    
    if max_iterations is not None:
        # Given iterations, find max N
        max_N_calc = max_items_with_3_balls(max_iterations)
        results["calculated_max_N"] = max_N_calc
        results["iterations_needed"] = max_iterations
        results["is_solvable"] = True
    elif max_N is not None:
        # Given N, find iterations needed
        iterations_needed = find_iterations_for_n(max_N)
        results["calculated_max_N"] = max_items_with_3_balls(iterations_needed)
        results["iterations_needed"] = iterations_needed
        results["is_solvable"] = max_N <= results["calculated_max_N"]
    
    return results


def print_results(results):
    """Pretty print the results."""
    print("=" * 50)
    print("BALL PROBLEM SOLVER (3 Balls)")
    print("=" * 50)
    print(f"Max balls: {results['max_balls']}")
    if results["max_iterations"] is not None:
        print(f"Max iterations given: {results['max_iterations']}")
    if results["max_N"] is not None:
        print(f"Max N given: {results['max_N']}")
    print("-" * 50)
    print(f"Calculated max N: {results['calculated_max_N']}")
    print(f"Iterations needed: {results['iterations_needed']}")
    print(f"Solvable: {results['is_solvable']}")
    
    if results["is_solvable"] and results["max_N"] is not None:
        print(f"Maximum N for {results['max_iterations']} iterations: {results['calculated_max_N']}")
    print("=" * 50)


def demonstrate_search():
    """Demonstrate the balanced ternary search algorithm."""
    print("\n" + "=" * 50)
    print("DEMONSTRATION: Balanced Ternary Search")
    print("=" * 50)
    
    # Test with N=20 items and 3 iterations (since 3^3=27, (27-1)/2=13, need 4 iterations)
    # Actually for N=20, we need: (3^3-1)/2=13 < 20, so we need 4 iterations
    # (3^4-1)/2=40, so 4 iterations can handle up to 40 items
    
    N = 20
    iterations = 4  # Since (3^4 - 1) / 2 = 40 >= 20
    
    items = list(range(1, N + 1))
    target = 15  # Find item 15
    
    print(f"Searching for item {target} among {N} items with {iterations} iterations")
    print(f"Items: {items}")
    print("-" * 50)
    
    # Adjust target index to 0-based
    target_idx = target - 1
    
    found, used, path = balanced_ternary_search(items, target_idx, iterations)
    
    print(f"Found: {found}")
    print(f"Iterations used: {used}")
    print(f"Path: {path}")
    
    # Calculate max N for different iterations
    print("\n" + "-" * 50)
    print("Maximum N for different iterations:")
    for i in range(1, 7):
        max_n = max_items_with_3_balls(i)
        print(f"  {i} iterations: max N = {max_n}")


if __name__ == "__main__":
    # Example 1: Given iterations = 3, find max N
    print("Example 1: Given iterations = 3")
    results1 = solve_ball_problem(max_iterations=3)
    print_results(results1)
    
    # Example 2: Given N = 20, find iterations needed
    print("\nExample 2: Given N = 20")
    results2 = solve_ball_problem(max_N=20)
    print_results(results2)
    
    # Example 3: Given N = 99, find iterations needed
    print("\nExample 3: Given N = 99")
    results3 = solve_ball_problem(max_N=99)
    print_results(results3)
    
    # Demonstrate the search algorithm
    demonstrate_search()