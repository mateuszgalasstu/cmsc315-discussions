"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""

import random
import time


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Make a copy so the original list is not changed. This lets the same
    # list be passed to merge_sort afterward for a fair comparison.
    result = lst.copy()
    n = len(result)

    # Each pass through the outer loop moves the largest remaining value
    # to the end of the list, like a bubble rising to the top.
    for i in range(n - 1):
        swapped = False

        # The last i values are already in their final spots, so the inner
        # loop stops before reaching them.
        for j in range(n - 1 - i):
            # Compare two neighbors and swap them if they are out of order.
            # Using > instead of >= means equal values are never swapped,
            # which keeps bubble sort stable.
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        # If a full pass made no swaps, the list is already sorted, so
        # there is no reason to keep going.
        if not swapped:
            break

    # Bubble sort is O(n^2) in the average and worst case because it can
    # compare every pair of neighbors on every pass. With the swapped
    # check, an already sorted list only takes one pass, which is O(n).
    return result


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Base case: a list with 0 or 1 values is already sorted. Returning a
    # copy keeps the original list unchanged, just like bubble_sort.
    if len(lst) <= 1:
        return lst.copy()

    # Divide: split the list into a left half and a right half.
    middle = len(lst) // 2
    left_half = lst[:middle]
    right_half = lst[middle:]

    # Conquer: sort each half by calling merge_sort on it. The halves keep
    # getting split until they reach the base case.
    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    # Combine: merge the two sorted halves into one sorted list.
    # The list is split in half about log n times, and each level of
    # merging touches all n values, which makes merge sort O(n log n).
    return merge(sorted_left, sorted_right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    i = 0  # current position in the left list
    j = 0  # current position in the right list

    # Compare the front values of both lists and add the smaller one to the
    # result. Using <= means that when two values are equal, the one from
    # the left list goes first, which keeps merge sort stable.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # One list runs out first. Whatever is left in the other list is
    # already sorted, so it can be added to the end all at once.
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")

    # An unsorted list of 8 test scores.
    dataset1 = [72, 95, 58, 81, 66, 90, 47, 85]

    print(f"Original list:      {dataset1}")
    print(f"Bubble Sort result: {bubble_sort(dataset1)}")
    print(f"Merge Sort result:  {merge_sort(dataset1)}")

    # The original list is printed again to show that neither sort changed
    # it, since both functions work on a copy.
    print(f"Original after:     {dataset1}")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")

    # A second list with different values, including negative numbers.
    dataset2 = [14, -3, 27, 0, 9, -11, 33, 5, 18]

    bubble_result = bubble_sort(dataset2)
    merge_result = merge_sort(dataset2)

    print(f"Original list:      {dataset2}")
    print(f"Bubble Sort result: {bubble_result}")
    print(f"Merge Sort result:  {merge_result}")

    # Both algorithms should always produce the same sorted list. The only
    # difference is how much work they do to get there.
    print(f"Results match? {bubble_result == merge_result}")

    # Timing comparison on a much larger list to show how each algorithm
    # scales. random.seed() makes the list the same every time it runs.
    random.seed(315)
    large_list = [random.randint(1, 10000) for _ in range(3000)]

    start = time.perf_counter()
    large_bubble = bubble_sort(large_list)
    bubble_time = time.perf_counter() - start

    start = time.perf_counter()
    large_merge = merge_sort(large_list)
    merge_time = time.perf_counter() - start

    print(f"\nSorting {len(large_list):,} random values:")
    print(f"  Bubble Sort time: {bubble_time:.4f} seconds")
    print(f"  Merge Sort time:  {merge_time:.4f} seconds")
    print(f"  Results match? {large_bubble == large_merge}")

    # Bubble sort is much slower here. For 3,000 values, O(n^2) means
    # millions of comparisons, while O(n log n) is only about 35,000.
    # The bigger the list gets, the bigger this gap becomes.

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: Empty list.
    # Bubble sort's loops never run, and merge sort hits its base case
    # right away. Both return an empty list without any errors.
    print("Edge case 1: Empty list")
    print(f"  Bubble Sort: {bubble_sort([])}")
    print(f"  Merge Sort:  {merge_sort([])}")

    # Edge case 2: Single-element list.
    # A list with one value is already sorted, so both return it as is.
    print("\nEdge case 2: Single-element list")
    print(f"  Bubble Sort: {bubble_sort([42])}")
    print(f"  Merge Sort:  {merge_sort([42])}")

    # Edge case 3: Already sorted list.
    # This is bubble sort's best case. It makes one pass, finds no swaps,
    # and stops early. Merge sort still splits and merges everything, so
    # it does the same O(n log n) work no matter how the list is ordered.
    print("\nEdge case 3: Already sorted list")
    sorted_list = [1, 2, 3, 4, 5, 6, 7]
    print(f"  Bubble Sort: {bubble_sort(sorted_list)}")
    print(f"  Merge Sort:  {merge_sort(sorted_list)}")

    # Edge case 4: Reverse-sorted list.
    # This is bubble sort's worst case, because every pair of neighbors is
    # out of order and has to be swapped. Merge sort is not affected.
    print("\nEdge case 4: Reverse-sorted list")
    reverse_list = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    print(f"  Bubble Sort: {bubble_sort(reverse_list)}")
    print(f"  Merge Sort:  {merge_sort(reverse_list)}")

    # Edge case 5: Duplicate values.
    # Both algorithms keep all copies of repeated values. They are also
    # both stable, meaning equal values stay in the same order they
    # started in, because bubble sort only swaps when a value is strictly
    # greater and merge takes from the left list first when values tie.
    print("\nEdge case 5: List with duplicate values")
    duplicate_list = [5, 3, 8, 3, 5, 1, 8, 3]
    print(f"  Original:    {duplicate_list}")
    print(f"  Bubble Sort: {bubble_sort(duplicate_list)}")
    print(f"  Merge Sort:  {merge_sort(duplicate_list)}")




if __name__ == "__main__":
    main()