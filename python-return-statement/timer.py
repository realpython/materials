import time


def my_timer(func):
    def _timer(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Execution time: {end - start}")
        return result

    return _timer


@my_timer
def delayed_mean(sample):
    time.sleep(1)
    return sum(sample) / len(sample)


print(delayed_mean([10, 2, 4, 7, 9, 3, 9, 8, 6, 7]))
