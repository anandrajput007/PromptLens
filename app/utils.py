def calculate_prompt_score(word_count, sentence_count):

    score = 0

    if word_count > 20:
        score += 30

    if sentence_count > 1:
        score += 30

    if word_count > 50:
        score += 20

    score += 20

    return min(score, 100)