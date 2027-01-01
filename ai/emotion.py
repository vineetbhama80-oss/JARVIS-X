def detect_emotion(text):
    if "!" in text:
        return "excited"
    if "sad" in text:
        return "calm"
    return "neutral"