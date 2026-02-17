import string

def cleaning_text(text:str):
    words = text.lower()
    if "gluten" in words or "peanut" in words or "allergy" in words:
        text = text.translate(str.maketrans('', '', string.punctuation))
        return text.upper()
    else:
        return None


