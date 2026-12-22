from pprint import pprint

import nltk
from nltk.tokenize import word_tokenize

sagan_quote = """
If you wish to make an apple pie from scratch,
you must first invent the universe."""

words_in_sagan_quote = word_tokenize(sagan_quote)
pprint(nltk.pos_tag(words_in_sagan_quote))

nltk.help.upenn_tagset()

jabberwocky_excerpt = """
'Twas brillig, and the slithy toves did gyre and gimble in the wabe:
all mimsy were the borogoves, and the mome raths outgrabe."""

words_in_excerpt = word_tokenize(jabberwocky_excerpt)
pprint(nltk.pos_tag(words_in_excerpt))
