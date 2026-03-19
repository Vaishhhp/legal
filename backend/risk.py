risk_keywords = [
    "penalty", "breach", "liability", "termination",
    "fine", "illegal", "dispute", "lawsuit"
]

def risk_score(text):
    score = 0
    found = []

    for word in risk_keywords:
        if word in text.lower():
            score += 10
            found.append(word)

    return min(score, 100), found