import timeit

from sample_data import sample_text


def char_frequency_lbyl(text):
    counter = {}
    for char in text:
        if char in counter:
            counter[char] += 1
        else:
            counter[char] = 1
    return counter


def char_frequency_eafp(text):
    counter = {}
    for char in text:
        try:
            counter[char] += 1
        except KeyError:
            counter[char] = 1
    return counter


def best_time(function, text):
    return min(
        timeit.repeat(
            stmt="function(text)",
            number=1000,
            repeat=5,
            globals={"function": function, "text": text},
        )
    )


if __name__ == "__main__":
    print(char_frequency_lbyl(sample_text))
    print(char_frequency_eafp(sample_text))

    lbyl_time = best_time(char_frequency_lbyl, sample_text * 100)
    eafp_time = best_time(char_frequency_eafp, sample_text * 100)
    print(f"LBYL is {lbyl_time / eafp_time:.3f} times slower than EAFP")
