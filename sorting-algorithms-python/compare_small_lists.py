from random import randint

# Import the algorithms so that run_sorting_algorithm() can find them
# in __main__ through its "from __main__ import ..." setup code
from sorting import (  # noqa: F401
    bubble_sort,
    insertion_sort,
    merge_sort,
    quicksort,
    run_sorting_algorithm,
)

if __name__ == "__main__":
    # Generate a small array of ten random integer values
    array = [randint(0, 1000) for i in range(10)]

    # On a list this small, the recursive algorithms pay for
    # the overhead of recursion
    run_sorting_algorithm(algorithm="bubble_sort", array=array)
    run_sorting_algorithm(algorithm="insertion_sort", array=array)
    run_sorting_algorithm(algorithm="merge_sort", array=array)
    run_sorting_algorithm(algorithm="quicksort", array=array)
