sample = [42, 27, 40, 38]


def popped(sample, index=-1):
    item = sample.pop(index)
    return item


assert sample[-1] == popped(sample)
assert sample[1] == popped(sample, 1)

# The assertions removed two items. In optimized mode, they don't run, and
# the list stays intact.
print(sample)
