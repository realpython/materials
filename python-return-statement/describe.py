import statistics as st


def describe(sample):
    return st.mean(sample), st.median(sample), st.mode(sample)


sample = [10, 2, 4, 7, 9, 3, 9, 8, 6, 7]
mean, median, mode = describe(sample)
print(mean)
print(median)
print(mode)

desc = describe(sample)
print(desc)
print(type(desc))

print(divmod(15, 3))
print(divmod(8, 3))
