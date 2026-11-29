# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

For this assignment, I implemented Bubble Sort and Merge Sort in Python and compared them on two datasets, a large list of random values, and several edge cases. Both functions returned a new sorted list and left the original list unchanged, so the same list could be passed to both algorithms for a fair comparison.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

### Implement Bubble Sort
I wrote `bubble_sort()` so that it made a copy of the list, then used two loops to compare neighboring values and swap them when they were out of order. Each pass moved the largest remaining value to the end, so the inner loop skipped the values that were already in place. I added a `swapped` flag so the function stopped early when a full pass made no swaps.

### Implement Merge Sort
I wrote `merge_sort()` as a recursive function. The base case returned a copy of any list with 0 or 1 values. Otherwise, it split the list in half, called itself on each half, and passed the two sorted halves to `merge()`. The `merge()` function compared the front values of both halves, added the smaller one to a new list, and then added whatever was left over at the end. I used `<=` in the comparison so equal values from the left half went first, which kept the sort stable.

### Understand divide-and-conquer
Merge sort showed the three steps of divide-and-conquer. It divided the list into halves, conquered each half by sorting it recursively, and combined the sorted halves with `merge()`. I explained each of these steps in the code comments.

### Compare algorithm efficiency
I documented in the comments that bubble sort was O(n²) in the average and worst case and O(n) on an already sorted list because of the early stop. Merge sort was O(n log n) in every case, because the list was split about log n times and each level of merging handled all n values.

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

### 1. Test Bubble Sort and Merge Sort
Every test in the program ran both algorithms on the same list and printed both results. Both algorithms produced the same sorted output in every test.

### 2. Multiple datasets
- **Dataset #1:** I sorted 8 test scores, `[72, 95, 58, 81, 66, 90, 47, 85]`. Both algorithms returned `[47, 58, 66, 72, 81, 85, 90, 95]`, and the original list was printed again to show it had not changed.
- **Dataset #2:** I sorted a list that included negative numbers, `[14, -3, 27, 0, 9, -11, 33, 5, 18]`. Both returned `[-11, -3, 0, 5, 9, 14, 18, 27, 33]`, and the program confirmed the results matched.

### 3. Edge cases
- **Empty list:** Both returned `[]` without errors. Bubble sort's loops never ran, and merge sort reached its base case right away.
- **Single-element list:** Both returned the list unchanged, since one value was already sorted.
- **Already sorted list:** Bubble sort made one pass, found no swaps, and stopped early, which was its best case. Merge sort still split and merged the whole list.
- **Reverse-sorted list:** This was bubble sort's worst case, since every pair of neighbors had to be swapped. Merge sort was not affected by the order.
- **Duplicate values:** Both algorithms kept every copy of the repeated values and kept equal values in their original order, which showed that both were stable.

### 4. Performance analysis
I timed both algorithms on a list of 3,000 random values. Bubble sort took about 0.37 seconds, while merge sort took about 0.006 seconds, which was roughly 60 times faster. The exact times changed slightly between runs, but merge sort was always much faster. For 3,000 values, O(n²) meant millions of comparisons, while O(n log n) was only about 35,000.

### 5. Real-world sorting example
I used test scores for my datasets, like a teacher sorting a gradebook. For a larger real-world example, I chose a streaming platform sorting a big list of shows by rating. Merge sort fits this well because it stays fast on large lists, it is stable so shows with the same rating keep their original order, and its halves can be sorted on different servers at the same time and then merged.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

### My Reflection

This assignment helped me understand why time complexity matters in practice and not just on paper. I also got more practice with recursion, especially seeing how merge sort keeps splitting the list until it reaches a base case and then builds the sorted list back up.

One challenge I had was understanding how the merge step put the halves back together in the right order. Tracing through a small list by hand helped me see how the two position counters moved. I also had to make sure bubble sort did not change the original list, so I made a copy first.

Bubble sort compares neighbors and swaps them, which takes O(n²) time, while merge sort splits and merges the list in O(n log n) time. On 3,000 values, bubble sort took about 0.37 seconds and merge sort took about 0.006 seconds. The tradeoff is that bubble sort is simple and sorts in place without extra memory, while merge sort is faster but needs extra memory for the merged lists. Bubble sort only makes sense for very small or nearly sorted lists, and merge sort is the better choice for large datasets.