import nltk
from nltk.tokenize import sent_tokenize

def extract_claims(text):

    sentences = sent_tokenize(text)

    claims = []

    seen = set()

    for sentence in sentences:

        sentence = sentence.strip()

        # Remove prefixes
        sentence = sentence.replace(
            "Answer:",
            ""
        ).strip()

        sentence = sentence.replace(
            "Question:",
            ""
        ).strip()

        # Ignore tiny junk text
        if len(sentence) < 15:
            continue

        # Remove duplicates
        if sentence in seen:
            continue

        seen.add(sentence)

        claims.append(sentence)

    return claims