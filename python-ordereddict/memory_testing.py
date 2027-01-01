from collections import OrderedDict
import sys

ordereddict_memory = sys.getsizeof(OrderedDict.fromkeys(range(1000)))
dict_memory = sys.getsizeof(dict.fromkeys(range(1000)))
gain = 100 - dict_memory / ordereddict_memory * 100

print(f"OrderedDict: {ordereddict_memory} bytes")
print(f"dict:        {dict_memory} bytes ({gain:.2f}% lower)")
