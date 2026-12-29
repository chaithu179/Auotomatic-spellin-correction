
import re
from spellchecker import SpellChecker


# LOAD ENGLISH SPELLING DICTIONARY
spell = SpellChecker()


def correct_spelling(sentence):

    if not sentence or not sentence.strip():
        return ""

    words = re.findall(r"\w+|[^\w\s]|\s+", sentence)
    corrected_words = []

    for word in words:

        # KEEP SPACES AND PUNCTUATION
        if not word.isalpha():
            corrected_words.append(word)
            continue

        # REDUCE EXCESSIVE REPEATED LETTERS
        normalized = re.sub(r"(.)\1{2,}", r"\1\1", word.lower())

        # CHECK ENGLISH SPELLING
        if normalized in spell:
            corrected = normalized
        else:
            corrected = spell.correction(normalized)

        if corrected is None:
            corrected = normalized

        # PRESERVE CAPITALIZATION
        if word.isupper():
            corrected = corrected.upper()
        elif word.istitle():
            corrected = corrected.capitalize()

        corrected_words.append(corrected)

    return "".join(corrected_words)


# TEST SPELLING CORRECTION
if __name__ == "__main__":

    # CUSTOMIZE THIS: TEST ANY SENTENCE
    text = "she is an gfiood girlllll"

    print("Original Text:", text)
    print("Corrected Text:", correct_spelling(text))

