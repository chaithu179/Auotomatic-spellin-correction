
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


# PRETRAINED ENGLISH GRAMMAR CORRECTION MODEL
MODEL_NAME = "vennify/t5-base-grammar-correction"


print("Loading AI grammar correction model...")

# LOAD TOKENIZER
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

# LOAD AI MODEL
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

# USE CPU FOR EXECUTION
model.to("cpu")
model.eval()

print("AI model loaded successfully!")


def ai_correct_grammar(sentence):

    # CHECK EMPTY INPUT
    if not sentence or not sentence.strip():
        return ""

    # PREPARE INPUT
    input_text = "grammar: " + sentence.strip()

    inputs = tokenizer(
        input_text,
        return_tensors="pt",
        max_length=256,
        truncation=True
    )

    # GENERATE CORRECTED SENTENCE
    with torch.inference_mode():

        outputs = model.generate(
            **inputs,
            max_new_tokens=256,
            num_beams=4,
            do_sample=False
        )

    # CONVERT OUTPUT INTO TEXT
    corrected_text = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return corrected_text.strip()


# TEST THE AI CORRECTION
if __name__ == "__main__":

    # CUSTOMIZE THIS: TRY ANY ENGLISH SENTENCE
    user_text = "She don't likes playing cricket."

    corrected_text = ai_correct_grammar(user_text)

    print("\nOriginal Text:", user_text)
    print("AI Corrected Text:", corrected_text)

