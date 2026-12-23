import timeit

from sample_data import sample_text


def word_frequency_lbyl(text):
    counter = {}
    for word in text.split():
        if word in counter:
            counter[word] += 1
        else:
            counter[word] = 1
    return counter


def word_frequency_eafp(text):
    counter = {}
    for word in text.split():
        try:
            counter[word] += 1
        except KeyError:
            counter[word] = 1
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
    print(word_frequency_lbyl(sample_text))
    print(word_frequency_eafp(sample_text))

    lbyl_time = best_time(word_frequency_lbyl, sample_text)
    eafp_time = best_time(word_frequency_eafp, sample_text)
    print(f"EAFP is {eafp_time / lbyl_time:.3f} times slower than LBYL")
