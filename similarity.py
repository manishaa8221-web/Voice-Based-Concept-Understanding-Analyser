from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def calculate_similarity(reference_text, user_text):
    score = util.cos_sim(
        model.encode(reference_text),
        model.encode(user_text)
    )

    return float(score[0][0])