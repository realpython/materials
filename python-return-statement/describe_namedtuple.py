import statistics as st
from collections import namedtuple

Desc = namedtuple("Desc", ["mean", "median", "mode"])


def describe(sample):
    return Desc(
        st.mean(sample),
        st.median(sample),
        st.mode(sample),
    )


sample = [10, 2, 4, 7, 9, 3, 9, 8, 6, 7]
stat_desc = describe(sample)
print(stat_desc)

# Get the mean by its attribute name
print(stat_desc.mean)

# Get the median by its index
print(stat_desc[1])

# Unpack the values into three variables
mean, median, mode = describe(sample)
print(mean)
print(mode)
