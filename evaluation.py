def evaluate_similarity(score):
    if score >= 0.90:
        return "Excellent"
    elif score >= 0.75:
        return "Good"
    elif score >= 0.50:
        return "Partial"
    else:
        return "Poor"


def calculate_audio_score(duration, energy, zcr):
    score = 100

    # Duration
    if duration < 5:
        score -= 20

    # Energy
    if energy < 0.03:
        score -= 20

    # ZCR
    if zcr > 0.25:
        score -= 10

    return max(score, 0)


def calculate_overall_score(similarity_percentage, audio_score):
    return (0.7 * similarity_percentage) + (0.3 * audio_score)


def generate_feedback(level, audio_score):
    if level == "Excellent":
        feedback = "Excellent understanding of the concept."
    elif level == "Good":
        feedback = "Good understanding with minor improvements needed."
    elif level == "Partial":
        feedback = "Partial understanding. Consider explaining the concept in more detail."
    else:
        feedback = "The explanation does not sufficiently match the expected concept."

    if audio_score < 60:
        feedback += " Audio quality could be improved."

    return feedback