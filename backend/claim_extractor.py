import nltk
from nltk.tokenize import sent_tokenize

def extract_claims(text):

    sentences = sent_tokenize(text)

    claims = []

    for sentence in sentences:

        sentence = sentence.strip()

        if sentence.lower().startswith("question"):
            continue

        if sentence.lower().startswith("answer"):
            sentence = sentence.replace("Answer:", "").strip()

        if len(sentence) > 10:
            claims.append(sentence)

    return claims