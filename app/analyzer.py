import re

def analyze_prompt(prompt: str):

    words = prompt.split()
    word_count = len(words)
    char_count = len(prompt)

    sentences = re.split(r'[.!?]+', prompt)
    sentence_count = len([s for s in sentences if s.strip() != ""])

    avg_sentence_length = word_count / sentence_count if sentence_count else 0

    return {
        "word_count": word_count,
        "char_count": char_count,
        "sentence_count": sentence_count,
        "avg_sentence_length": round(avg_sentence_length, 2)
    }