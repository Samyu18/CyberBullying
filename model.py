from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="unitary/toxic-bert",
    framework="pt"
)

def detect_bullying(text):
    r = classifier(text)[0]
    score = r["score"]

    if score >= 0.85:
        severity = "High"
    elif score >= 0.6:
        severity = "Medium"
    else:
        severity = "Low"

    return r["label"], severity, round(score, 2)
