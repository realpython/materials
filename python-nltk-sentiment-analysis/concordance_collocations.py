import nltk

text = nltk.Text(nltk.corpus.state_union.words())
text.concordance("america", lines=5)

concordance_list = text.concordance_list("america", lines=2)
for entry in concordance_list:
    print(entry.line)

words: list[str] = nltk.word_tokenize(
    """Beautiful is better than ugly.
    Explicit is better than implicit.
    Simple is better than complex."""
)
text = nltk.Text(words)
fd = text.vocab()  # Equivalent to fd = nltk.FreqDist(words)
fd.tabulate(3)

words = [w for w in nltk.corpus.state_union.words() if w.isalpha()]
finder = nltk.collocations.TrigramCollocationFinder.from_words(words)
print(finder.ngram_fd.most_common(2))
finder.ngram_fd.tabulate(2)
