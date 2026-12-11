import nltk

words = [w for w in nltk.corpus.state_union.words() if w.isalpha()]
stopwords = nltk.corpus.stopwords.words("english")
words = [w for w in words if w.lower() not in stopwords]

fd = nltk.FreqDist(words)
print(fd.most_common(3))
fd.tabulate(3)

print(fd["America"])
print(fd["america"])  # Note this doesn't result in a KeyError
print(fd["AMERICA"])

lower_fd = nltk.FreqDist([w.lower() for w in fd])
print(lower_fd.most_common(3))
