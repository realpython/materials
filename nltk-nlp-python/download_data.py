import nltk

PACKAGES = [
    "punkt_tab",
    "stopwords",
    "averaged_perceptron_tagger_eng",
    "tagsets_json",
    "wordnet",
    "maxent_ne_chunker_tab",
    "words",
    "book",
]

for package in PACKAGES:
    nltk.download(package)
