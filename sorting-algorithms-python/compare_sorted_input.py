# Import the algorithms so that run_sorting_algorithm() can find them
# in __main__ through its "from __main__ import ..." setup code
from sorting import (  # noqa: F401
    ARRAY_LENGTH,
    insertion_sort,
    merge_sort,
    quicksort,
    run_sorting_algorithm,
    timsort,
)

if __name__ == "__main__":
    # Generate a sorted array of ARRAY_LENGTH items
    array = [i for i in range(ARRAY_LENGTH)]

    # Call each of the functions
    run_sorting_algorithm(algorithm="insertion_sort", array=array)
    run_sorting_algorithm(algorithm="merge_sort", array=array)
    run_sorting_algorithm(algorithm="quicksort", array=array)
    run_sorting_algorithm(algorithm="timsort", array=array)
