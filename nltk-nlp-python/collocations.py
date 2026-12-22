import nltk
from nltk.book import text8
from nltk.stem import WordNetLemmatizer

text8.collocations()

lemmatizer = WordNetLemmatizer()

lemmatized_words = [lemmatizer.lemmatize(word) for word in text8]

new_text = nltk.Text(lemmatized_words)
new_text.collocations()
