"""
Sorting Assignment Starter Code
Implement five sorting algorithms and benchmark their performance.
"""

import json
import time
import random
import tracemalloc
# Allows the checkmarks and other Unicode characters to display correctly in the console
import sys
sys.stdout.reconfigure(encoding='utf-8')


# ============================================================================
# PART 1: SORTING IMPLEMENTATIONS
# ============================================================================

def bubble_sort(arr):
    """
    Sort array using bubble sort algorithm.
    
    Bubble sort repeatedly steps through the list, compares adjacent elements,
    and swaps them if they're in the wrong order.
    
    Args:
        arr (list): List of integers to sort
    
    Returns:
        list: Sorted list in ascending order
    
    Example:
        bubble_sort([64, 34, 25, 12, 22, 11, 90]) returns [11, 12, 22, 25, 34, 64, 90]
    """
    
    # Create a copy of the list to avoid modifying the original
    num_list = arr.copy()
    n = len(num_list)

    # Loop over all values
    for i in range(n - 1):
        # Loop to compare adjacent elements
        for j in range(n - 1 - i):
           if num_list[j] > num_list[j + 1]:
              # Swap elements
              num_list[j], num_list[j + 1] = num_list[j + 1], num_list[j]

    return num_list

def selection_sort(arr):
    """
    Sort array using selection sort algorithm.
    
    Selection sort divides the list into sorted and unsorted regions, repeatedly
    selecting the minimum element from unsorted region and moving it to sorted region.
    
    Args:
        arr (list): List of integers to sort
    
    Returns:
        list: Sorted list in ascending order
    
    Example:
        selection_sort([64, 34, 25, 12, 22, 11, 90]) returns [11, 12, 22, 25, 34, 64, 90]
    """

    # Create a copy of the list to avoid modifying the original
    num_list = arr.copy()
    n = len(num_list)

    # Loop over all values
    for i in range(n):
        min_index = i

        # Loop through the unsorted elements to find the minimum
        for j in range(i + 1, n):
            if num_list[j] < num_list[min_index]:
                min_index = j

        # Swap the minimum into the correct position
        num_list[i], num_list[min_index] = num_list[min_index], num_list[i]

    return num_list

def insertion_sort(arr):
    """
    Sort array using insertion sort algorithm.
    
    Insertion sort builds the final sorted array one item at a time, inserting
    each element into its proper position in the already-sorted portion.
    
    Args:
        arr (list): List of integers to sort
    
    Returns:
        list: Sorted list in ascending order
    
    Example:
        insertion_sort([64, 34, 25, 12, 22, 11, 90]) returns [11, 12, 22, 25, 34, 64, 90]
    """

    # Create a copy of the list to avoid modifying the original
    num_list = arr.copy()
    n = len(num_list)

    # Start from index 1 because a single element list is already "sorted"
    for i in range(1, n):
        key = num_list[i]          
        j = i - 1                  

        # Shift elements until the correct position is found
        while j >= 0 and num_list[j] > key:
            num_list[j + 1] = num_list[j]
            j -= 1

        # Insert the key into its correct position
        num_list[j + 1] = key

    return num_list

def merge_sort(arr):
    """
    Sort array using merge sort algorithm.
    
    Merge sort is a divide-and-conquer algorithm that divides the array into halves,
    recursively sorts them, and then merges the sorted halves.
    
    Args:
        arr (list): List of integers to sort
    
    Returns:
        list: Sorted list in ascending order
    
    Example:
        merge_sort([64, 34, 25, 12, 22, 11, 90]) returns [11, 12, 22, 25, 34, 64, 90]
    """
    
    # Base Case: A list with 1 or fewer elements is already sorted
    if len(arr) <= 1:
        return arr

    # Split the list into two halves and recursively sort them
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    # Merge the sorted halves
    return merge(left_half, right_half)

# Helper function to merge two sorted lists
def merge(left, right):
    sorted_list = []
    i = j = 0

    # Merge while both lists have elements
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    # Append any remaining elements
    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])

    return sorted_list


# ============================================================================
# PART 2: STABILITY DEMONSTRATION
# ============================================================================
def is_stable(sorted_list):
    last_seen = {}
    for item in sorted_list:
        price = item["price"]
        pos = item["original_position"]

        if price not in last_seen:
            last_seen[price] = pos
        else:
            if pos < last_seen[price]:
                return False
            last_seen[price] = pos
    return True

def demonstrate_stability():
    """
    Demonstrate which sorting algorithms are stable by sorting products by price.
    
    Creates a list of product dictionaries with prices and original order.
    Sorts by price and checks if products with same price maintain original order.
    
    Returns:
        dict: Results showing which algorithms preserved order for equal elements
    """
    # Sample products with duplicate prices
    products = [
        {"name": "Widget A", "price": 1999, "original_position": 0},
        {"name": "Gadget B", "price": 999, "original_position": 1},
        {"name": "Widget C", "price": 1999, "original_position": 2},
        {"name": "Tool D", "price": 999, "original_position": 3},
        {"name": "Widget E", "price": 1999, "original_position": 4},
    ]
    
    # TODO: Sort products by price using each algorithm
    # Hint: You'll need to modify your sorting functions to work with dictionaries
    # Hint: Or extract prices, sort them, and check if stable algorithms maintain original order
    # Hint: For stable sort: items with price 999 should stay in order (B before D)
    # Hint: For stable sort: items with price 1999 should stay in order (A before C before E)
    
    results = {
        "bubble_sort": "Not tested",
        "selection_sort": "Not tested", 
        "insertion_sort": "Not tested",
        "merge_sort": "Not tested"
    }
    
    sortable_items = [
        [p["price"], p["original_position"], p]
        for p in products
    ]

    results = {}

    # Bubble Sort
    bubble_sorted = bubble_sort(sortable_items.copy())
    # Limit to price and original position for stability check
    bubble_products = [item[2] for item in bubble_sorted]
    results["bubble_sort"] = "Stable" if is_stable(bubble_products) else "Unstable"

    # Selection Sort
    selection_sorted = selection_sort(sortable_items.copy())
    # Limit to price and original position for stability check
    selection_products = [item[2] for item in selection_sorted]
    results["selection_sort"] = "Stable" if is_stable(selection_products) else "Unstable"

    # Insertion Sort
    insertion_sorted = insertion_sort(sortable_items.copy())
    # Limit to price and original position for stability check
    insertion_products = [item[2] for item in insertion_sorted]
    results["insertion_sort"] = "Stable" if is_stable(insertion_products) else "Unstable"

    # Merge Sort
    merge_sorted = merge_sort(sortable_items.copy())
    # Limit to price and original position for stability check
    merge_products = [item[2] for item in merge_sorted]
    results["merge_sort"] = "Stable" if is_stable(merge_products) else "Unstable"

    return results


# ============================================================================
# PART 3: PERFORMANCE BENCHMARKING
# ============================================================================

def load_dataset(filename):
    """Load a dataset from JSON file."""
    with open(f"datasets/{filename}", "r") as f:
        return json.load(f)


def load_test_cases():
    """Load test cases for validation."""
    with open("datasets/test_cases.json", "r") as f:
        return json.load(f)


def test_sorting_correctness():
    """Test that sorting functions work correctly on small test cases."""
    print("="*70)
    print("TESTING SORTING CORRECTNESS")
    print("="*70 + "\n")
    
    test_cases = load_test_cases()
    
    test_names = ["small_random", "small_sorted", "small_reverse", "small_duplicates"]
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }
    
    for test_name in test_names:
        print(f"Test: {test_name}")
        print(f"  Input:    {test_cases[test_name]}")
        print(f"  Expected: {test_cases['expected_sorted'][test_name]}")
        print()
        
        for algo_name, algo_func in algorithms.items():
            try:
                result = algo_func(test_cases[test_name].copy())
                expected = test_cases['expected_sorted'][test_name]
                status = "✓ PASS" if result == expected else "✗ FAIL"
                print(f"    {algo_name:20s}: {result} {status}")
            except Exception as e:
                print(f"    {algo_name:20s}: ERROR - {str(e)}")
        
        print()


def benchmark_algorithm(sort_func, data):
    """
    Benchmark a sorting algorithm on given data.
    
    Args:
        sort_func: The sorting function to test
        data: The dataset to sort (will be copied so original isn't modified)
    
    Returns:
        tuple: (execution_time_ms, peak_memory_kb)
    """
    # Copy data so we don't modify original
    data_copy = data.copy()
    
    # Start memory tracking
    tracemalloc.start()
    
    # Measure execution time
    start_time = time.perf_counter()
    sort_func(data_copy)
    end_time = time.perf_counter()
    
    # Get peak memory usage
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    execution_time_ms = (end_time - start_time) * 1000
    peak_memory_kb = peak / 1024
    
    return execution_time_ms, peak_memory_kb


def benchmark_all_datasets():
    """Benchmark all sorting algorithms on all datasets."""
    print("\n" + "="*70)
    print("BENCHMARKING SORTING ALGORITHMS")
    print("="*70 + "\n")
    
    datasets = {
        "orders.json": ("Order Processing Queue", 50000, 5000),
        "products.json": ("Product Catalog", 100000, 5000),
        "inventory.json": ("Inventory Reconciliation", 25000, 5000),
        "activity_log.json": ("Customer Activity Log", 75000, 5000)
    }
    
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }
    
    for filename, (description, full_size, sample_size) in datasets.items():
        print(f"Dataset: {description} ({sample_size:,} element sample)")
        print("-" * 70)
        
        data = load_dataset(filename)
        # Use first sample_size elements for fair comparison
        data_sample = data[:sample_size]
        
        for algo_name, algo_func in algorithms.items():
            try:
                exec_time, memory = benchmark_algorithm(algo_func, data_sample)
                print(f"  {algo_name:20s}: {exec_time:8.2f} ms | {memory:8.2f} KB")
            except Exception as e:
                print(f"  {algo_name:20s}: ERROR - {str(e)}")
        
        print()


def analyze_stability():
    """Test and display which algorithms are stable."""
    print("="*70)
    print("STABILITY ANALYSIS")
    print("="*70 + "\n")
    
    print("Testing which algorithms preserve order of equal elements...\n")
    
    results = demonstrate_stability()
    
    for algo_name, stability in results.items():
        print(f"  {algo_name:20s}: {stability}")
    
    print()


if __name__ == "__main__":
    print("SORTING ASSIGNMENT - STARTER CODE")
    print("Implement the sorting functions above, then run tests.\n")
    
    # Uncomment these as you complete each part:
    
    test_sorting_correctness()
    benchmark_all_datasets()
    analyze_stability()
    
    print("\n⚠ Uncomment the test functions in the main block to run benchmarks!")