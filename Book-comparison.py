import spacy 
from collections import Counter
import pandas as pd 



nlp = spacy.load("en_core_web_sm")

with open("Book1.txt", "r", encoding = "utf-8")as file:
   book1_text = file.read()

with open ("Book2.txt", "r", encoding = "utf-8")as file:
    book2_text = file.read()


def preprocess(text):
    doc = nlp(text)
    words = [token.lemma_ for token in doc if token.is_alpha and not token.is_stop]

    return doc, words

doc1, book1_words = preprocess(book1_text)
doc2, book2_words = preprocess(book2_text)


def word_analysis(words):

    word_count = len(words)
    word_frequency = Counter(words)
    uniques = len(set(words))
    lexical_richness = uniques/word_count if word_count != 0 else 0

    return word_count, word_frequency, uniques, lexical_richness


book1_word_count, book1_word_frequency, book1_unique_words, book1_word_richness = word_analysis(
    book1_words)
book2_word_count, book2_word_frequency, book2_unique_words, book2_word_richness = word_analysis(
    book2_words)


def sentence_analysis(doc, words):

    sentence = list(doc.sents)
    sentence_count = len(sentence)
    word_count = len(words)

    avg_sentence_length = word_count/sentence_count if sentence_count != 0 else 0

    return sentence_count, avg_sentence_length

book1_sentence_count, book1_avg_sentence = sentence_analysis(doc1, book1_words)
book2_sentence_count, book2_avg_sentence = sentence_analysis(doc2, book2_words)

w1 = (book1_word_count, book1_word_frequency, book1_unique_words, book1_word_richness)
w2 = (book2_word_count, book2_word_frequency, book2_unique_words, book2_word_richness)

s1 = (book1_sentence_count, book1_avg_sentence)
s2 = (book2_sentence_count, book2_avg_sentence)

word_df = pd.DataFrame([w1,w2] ,index =["Book 1", "Book 2"])
sentence_df = pd.DataFrame([s1,s2], index=["Book1" , "Book 2"])


print("WORD ANALYSIS")
print(word_df)

print("\n SENTENCE ANALYSIS")
print(sentence_df)


word_df.plot(kind="bar")
sentence_df.plot(kind="bar")