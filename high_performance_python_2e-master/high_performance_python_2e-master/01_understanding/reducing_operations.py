import timeit  # Module for measuring execution time of small code snippets


def search_fast(haystack, needle):
    """
    FAST VERSION: Uses early return to exit immediately when item is found.
    
    Performance: O(1) best case (item at start), O(n) worst case (item at end or not found)
    - Stops searching as soon as needle is found
    - Doesn't waste time checking remaining items
    - This is the optimal approach for linear search
    """
    for item in haystack:
        if item == needle:
            return True  # Early return - exits function immediately, saving time
    return False  # Only reached if needle not found


def search_slow(haystack, needle):
    """
    SLOW VERSION: Always iterates through entire list, even after finding the item.
    
    Performance: Always O(n) - must check every item regardless of when found
    - Continues looping even after finding the needle
    - Wastes CPU cycles on unnecessary comparisons
    - This is an anti-pattern - never do this!
    """
    return_value = False
    for item in haystack:
        if item == needle:
            return_value = True  # Sets flag but keeps looping - inefficient!
    return return_value  # Returns after checking ALL items


def search_unknown1(haystack, needle):
    """
    Uses any() with GENERATOR EXPRESSION (parentheses, not brackets).
    
    Performance: Similar to search_fast - lazy evaluation
    - Generator expression: (item == needle for item in haystack)
    - any() stops as soon as it finds a True value (short-circuit evaluation)
    - Memory efficient: doesn't create intermediate list
    - Only evaluates items until first match found
    """
    return any((item == needle for item in haystack))  # Generator: lazy, memory-efficient


def search_unknown2(haystack, needle):
    """
    Uses any() with LIST COMPREHENSION (brackets, not parentheses).
    
    Performance: SLOWER - eager evaluation creates full list first
    - List comprehension: [item == needle for item in haystack]
    - Creates entire list of True/False values BEFORE any() checks them
    - Memory inefficient: allocates memory for all items
    - Wastes time building list even if item found early
    - This defeats the purpose of using any() for short-circuiting!
    """
    return any([item == needle for item in haystack])  # List: eager, memory-wasteful


if __name__ == "__main__":
    # Benchmarking setup
    iterations = 10000  # Number of times to run each test for statistical accuracy
    haystack = list(range(1000))  # Create list [0, 1, 2, ..., 999] with 1000 items
    # Setup string tells timeit what to import before running the statement
    setup = "from __main__ import (haystack, needle, search_fast, search_slow)"

    # Test Case 1: Needle near the START of the list
    # This should show biggest performance difference between fast/slow
    needle = 5  # Item is at index 5, so found very quickly
    print(
        f"Testing search speed with {len(haystack)} items and needle close to the head of the list"
    )

    # timeit runs the statement 'iterations' times and returns total time
    t = timeit.timeit(
        stmt="search_fast(haystack, needle)", setup=setup, number=iterations
    )
    # Divide by iterations to get average time per execution
    print(f"search_fast time: {t/iterations:.5e}")  # Scientific notation (e.g., 1.23e-06)

    t = timeit.timeit(
        stmt="search_slow(haystack, needle)", setup=setup, number=iterations
    )
    print(f"search_slow time: {t/iterations:.5e}")

    # Test Case 2: Needle near the END of the list
    # Both should be slower, but difference should be smaller
    needle = len(haystack) - 10  # Item is at index 990, found near the end
    print(
        f"Testing search speed with {len(haystack)} items and needle close to the tail of the list"
    )

    t = timeit.timeit(
        stmt="search_fast(haystack, needle)", setup=setup, number=iterations
    )
    print(f"search_fast time: {t/iterations:.5e}")

    t = timeit.timeit(
        stmt="search_slow(haystack, needle)", setup=setup, number=iterations
    )
    print(f"search_slow time: {t/iterations:.5e}")
