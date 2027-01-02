from scipy import spatial

a = [1, 2]
b = [2, 4]
c = [2.5, 4]
d = [4.5, 5]

print("Euclidean distance:")
print(repr(spatial.distance.euclidean(c, a)))
print(repr(spatial.distance.euclidean(c, b)))
print(repr(spatial.distance.euclidean(c, d)))

print("Cosine distance:")
print(repr(spatial.distance.cosine(c, a)))
print(repr(spatial.distance.cosine(c, b)))
print(repr(spatial.distance.cosine(c, d)))
print(repr(spatial.distance.cosine(a, b)))
