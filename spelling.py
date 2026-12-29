
import re
from spellchecker import SpellChecker


# ==========================================
# LOAD ENGLISH SPELLING DICTIONARY
# ==========================================

spell = SpellChecker(language="en")


# ==========================================
# REDUCE EXCESSIVE REPEATED LETTERS
# ==========================================

def correct_repeated_letters(sentence):

    if not sentence or not sentence.strip():
        return ""

    def normalize_word(match):

        word = match.group(0)

        # CUSTOMIZE THIS: Maximum consecutive repeated letters
        normalized = re.sub(r"(.)\1{2,}", r"\1\1", word)

        return normalized

    return re.sub(r"[A-Za-z]+", normalize_word, sentence)


# ==========================================
# ENGLISH SPELLING CORRECTION
# ==========================================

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

        # PRESERVE ORIGINAL CAPITALIZATION
        original_word = word

        normalized = re.sub(
            r"(.)\1{2,}",
            r"\1\1",
            word.lower()
        )

        # CHECK SPELLING
        if normalized in spell:
            corrected = normalized

        else:
            suggestion = spell.correction(normalized)

            if suggestion is None:
                corrected = normalized
            else:
                corrected = suggestion

        # RESTORE CAPITALIZATION
        if original_word.isupper():
            corrected = corrected.upper()

        elif original_word.istitle():
            corrected = corrected.capitalize()

        corrected_words.append(corrected)

    return "".join(corrected_words)


# ==========================================
# TEST THE SPELLING MODULE
# ==========================================

if __name__ == "__main__":

    # CUSTOMIZE THIS: TEST ANY ENGLISH SENTENCE

    user_text = "she is an gfiood girlllll"

    print("Original Text:", user_text)

    print(
        "Repeated Letter Correction:",
        correct_repeated_letters(user_text)
    )

    print(
        "Spelling Correction:",
        correct_spelling(user_text)
    )
