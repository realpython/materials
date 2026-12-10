from pprint import pprint

import nltk
from nltk.tokenize import word_tokenize

lotr_quote = "It's a dangerous business, Frodo, going out your door."

words_in_lotr_quote = word_tokenize(lotr_quote)
print(words_in_lotr_quote)

lotr_pos_tags = nltk.pos_tag(words_in_lotr_quote)
pprint(lotr_pos_tags)

grammar = "NP: {<DT>?<JJ>*<NN>}"

chunk_parser = nltk.RegexpParser(grammar)

tree = chunk_parser.parse(lotr_pos_tags)
tree.pretty_print()
