
import language_tool_python


# INITIALIZE ENGLISH GRAMMAR CHECKER
grammar_tool = language_tool_python.LanguageTool("en-US")


def correct_grammar(sentence):

    # CHECK EMPTY INPUT
    if not sentence or not sentence.strip():
        return ""

    # DETECT GRAMMAR MISTAKES
    matches = grammar_tool.check(sentence)

    # APPLY AUTOMATIC CORRECTIONS
    corrected_sentence = language_tool_python.utils.correct(
        sentence, matches
    )

    return corrected_sentence


def find_grammar_mistakes(sentence):

    if not sentence or not sentence.strip():
        return []

    matches = grammar_tool.check(sentence)

    mistakes = []

    for match in matches:
        mistakes.append({
            "error": match.message,
            "suggestions": match.replacements[:3]
        })

    return mistakes


# TEST THE MODULE
if __name__ == "__main__":

    # CUSTOMIZE THIS: TEST ANY SENTENCE
    user_text = "She don't likes playing cricket."

    print("Original Text:", user_text)
    print("Corrected Text:", correct_grammar(user_text))
    print("Grammar Mistakes:", find_grammar_mistakes(user_text))

    grammar_tool.close()

