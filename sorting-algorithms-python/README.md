# Sorting Algorithms in Python

This folder contains the sample code for the Real Python tutorial [Sorting Algorithms in Python](https://realpython.com/sorting-algorithms-python/).

## Setup

The scripts only use Python's standard library, so there's nothing to install. You need Python 3.6 or later. The code was tested on Python 3.15.

## Usage

`sorting.py` holds the timing helper `run_sorting_algorithm()` and the five implementations from the tutorial: `bubble_sort()`, `insertion_sort()`, `merge_sort()`, `quicksort()`, and `timsort()`. Run it to time Python's built-in `sorted()` on ten thousand random integers:

```sh
$ python sorting.py
Algorithm: sorted. Minimum execution time: 0.012366476000011062
```

To time one of the tutorial's implementations, replace `"sorted"` in the `run_sorting_algorithm()` call at the bottom of `sorting.py` with the name of the function, as the tutorial does in each *Timing Your ... Implementation* section. Bubble sort and insertion sort take a while on ten thousand elements: the timer runs each sort ten times, three times over, so expect a minute or two.

The other two scripts reproduce the tutorial's comparison experiments:

| Script | Tutorial section |
| --- | --- |
| `compare_small_lists.py` | Analyzing the Strengths and Weaknesses of Merge Sort and Quicksort |
| `compare_sorted_input.py` | Timing Your Timsort Implementation |

```sh
$ python compare_sorted_input.py
Algorithm: insertion_sort. Minimum execution time: 0.007926892999989832
Algorithm: merge_sort. Minimum execution time: 0.13817172599999594
Algorithm: quicksort. Minimum execution time: 0.09840174600003593
Algorithm: timsort. Minimum execution time: 0.08229737900001055
```

Your timings will differ depending on your hardware, but the ordering should stay the same.
