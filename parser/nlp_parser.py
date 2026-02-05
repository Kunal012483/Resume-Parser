import spacy
nlp = spacy.load("en_core_web_sm")

def extract_name(text):
    # Split text into lines
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    # Only look at the first 5 lines (name usually here)
    top_text = " ".join(lines[:5])
    doc = nlp(top_text)

    for ent in doc.ents:
        if ent.label_ == "PERSON":
            # Avoid words like "Resume" or "Curriculum Vitae"
            if not any(x in ent.text.lower() for x in ["resume", "curriculum", "vitae"]):
                return ent.text

    # Fallback: first line (if short)
    first_line = lines[0]
    if len(first_line.split()) <= 4:
        return first_line
    return None
