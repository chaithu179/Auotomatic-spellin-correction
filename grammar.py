
import language_tool_python


# ==========================================
# INITIALIZE ENGLISH GRAMMAR CHECKER
# ==========================================

grammar_tool = language_tool_python.LanguageTool("en-US")


# ==========================================
# AUTOMATIC GRAMMAR CORRECTION
# ==========================================

def correct_grammar(sentence):

    if not sentence or not sentence.strip():
        return ""

    try:
        matches = grammar_tool.check(sentence)

        corrected_sentence = language_tool_python.utils.correct(
            sentence,
            matches
        )

        return corrected_sentence.strip()

    except Exception as error:
        print("Grammar correction error:", error)
        return sentence.strip()


# ==========================================
# FIND GRAMMAR MISTAKES
# ==========================================

def find_grammar_mistakes(sentence):

    if not sentence or not sentence.strip():
        return []

    try:
        matches = grammar_tool.check(sentence)

        mistakes = []

        for match in matches:
            mistakes.append({
                "error": match.message,
                "suggestions": match.replacements[:3],
                "context": match.context,
                "rule_id": match.ruleId
            })

        return mistakes

    except Exception as error:
        print("Grammar checking error:", error)
        return []


# ==========================================
# CLOSE GRAMMAR CHECKER
# ==========================================

def close_grammar_tool():

    try:
        grammar_tool.close()

    except Exception as error:
        print("Unable to close grammar checker:", error)


# ==========================================
# TEST THE MODULE
# ==========================================

if __name__ == "__main__":

    # CUSTOMIZE THIS: TEST ANY ENGLISH SENTENCE

    user_text = "She don't likes playing cricket."

    print("Original Text:", user_text)

    print("Corrected Text:", correct_grammar(user_text))

    print("Grammar Mistakes:", find_grammar_mistakes(user_text))

    close_grammar_tool()
