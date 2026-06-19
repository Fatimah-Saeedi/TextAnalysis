from collections import Counter
from nltk.corpus import stopwords
import spacy 


nlp=spacy.load("en_core_web_sm")

with open("first-chapter.txt", "r", encoding="utf-8") as file:
    text = file.read()

doc=nlp(text)

words = [token.text for token in doc if token.is_alpha]

stop_words =set(stopwords.words("english"))

words = [w for w in words if w not in stop_words]

word_count=len(words)

word_frequency=Counter(words)

top_words=word_frequency.most_common(5)

lexical_richness = len(set(words))/len(words)

sentence_count=len(list(doc.sents))

avg_sentence_length= word_count/sentence_count if sentence_count !=0 else 0

print(f"""
The text contains [{word_count}] words and [{sentence_count}] sentences.
On average, each sentence has about [{avg_sentence_length:.2f}] words and the most frequent words are: {top_words}
The lexical richness of the text is [{lexical_richness:.2f}], indicating how varied the vocabulary is.
""")
