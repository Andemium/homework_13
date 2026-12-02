def normalize_tag(text):
    text = text.strip()

    if not text:
        raise ValueError("Tag cannot be empty")

    return text.lower()