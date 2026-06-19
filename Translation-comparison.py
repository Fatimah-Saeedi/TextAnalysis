from collections import Counter
import string
import re
import matplotlib.pyplot as plt



with open("machine-translation.txt", "r", encoding="utf-8") as file:
    machine_text = file.read()

with open("human-translation.txt", "r", encoding="utf-8") as file:
    human_text = file.read()


def normalize_text(text):

    text = text.lower()
    words = text.split()
    words = [w.strip(string.punctuation) for w in words]
    words = [w for w in words if w != ""]

    return words


machine_words = normalize_text(machine_text)
human_words = normalize_text(human_text)


def word_analysis(words):

    word_count = len(words)
    word_frequency = Counter(words)
    uniques = len(set(words))
    lexical_richness = uniques/word_count if word_count != 0 else 0

    return word_count, word_frequency, lexical_richness


machine_word_count, machine_word_frequency, machine_word_richness = word_analysis(machine_words)
human_word_count, human_word_frequency, human_word_richness = word_analysis(human_words)


def sentence_analysis(text):

    sentences = re.split(r'[.!؟?]+', text)
    sentences = [s.strip() for s in sentences if s.strip() != ""]
    sentence_count = len(sentences)

    return sentence_count


machine_sentence_count = sentence_analysis(machine_text)
human_sentence_count = sentence_analysis(human_text)

machine_sentence_avg = machine_word_count/machine_sentence_count if machine_sentence_count != 0 else 0
human_sentence_avg = human_word_count/human_sentence_count if human_sentence_count != 0 else 0



labels = ["Human", "Machine"]

richness = [human_word_richness, machine_word_richness]
sentence_len = [human_sentence_avg, machine_sentence_avg]
word_count = [len(human_words), len(machine_words)]

plt.style.use("seaborn-v0_8-darkgrid")

fig, axs = plt.subplots(1, 3, figsize=(15, 4))

axs[0].bar(labels, richness)
axs[0].set_title("Lexical Richness")

axs[1].bar(labels, sentence_len)
axs[1].set_title("Avg Sentence Length")

axs[2].bar(labels, word_count)
axs[2].set_title("Word Count")

plt.tight_layout()

plt.savefig("comparison.png", dpi=300, bbox_inches="tight")   

plt.show()


print(f"""
The analysis shows that the human translation contains {len(human_words)} words distributed across {human_sentence_count} sentences. 
This results longer sentences with an average length of {human_sentence_avg:.2f} words. 
The lexical richness is {human_word_richness:.2f}, reflecting a slightly higher diversity in vocabulary usage.

In comparison, the machine translation contains {len(machine_words)} words and {machine_sentence_count} sentences. 
Its average sentence length is {machine_sentence_avg:.2f} words and the lexical richness is {machine_word_richness:.2f}, which shows a lower level of lexical variation compared to the human translation.
""")
