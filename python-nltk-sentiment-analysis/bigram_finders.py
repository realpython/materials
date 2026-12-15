import nltk

unwanted = nltk.corpus.stopwords.words("english")
unwanted.extend([w.lower() for w in nltk.corpus.names.words()])

positive_bigram_finder = nltk.collocations.BigramCollocationFinder.from_words(
    [
        w
        for w in nltk.corpus.movie_reviews.words(categories=["pos"])
        if w.isalpha() and w not in unwanted
    ]
)
negative_bigram_finder = nltk.collocations.BigramCollocationFinder.from_words(
    [
        w
        for w in nltk.corpus.movie_reviews.words(categories=["neg"])
        if w.isalpha() and w not in unwanted
    ]
)

print(positive_bigram_finder.ngram_fd.most_common(5))
print(negative_bigram_finder.ngram_fd.most_common(5))
