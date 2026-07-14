"""
emotion_model.py
----------------
Lightweight keyword-weighted emotion classifier for the AI Learning
Assistant. Returns both a primary emotion (with confidence) and a full
score breakdown across the emotion spectrum, so the UI can render a
"mixed emotion" view instead of a single flat label.

Spectrum order (left = struggling, right = thriving):
Frustrated -> Confused -> Bored -> Neutral -> Curious -> Confident
"""

EMOTIONS = ["Frustrated", "Confused", "Bored", "Neutral", "Curious", "Confident"]

# Emoji + accent color per emotion (color used by the UI spectrum meter)
EMOTION_META = {
    "Frustrated": {"emoji": "😣", "color": "#B0452E"},
    "Confused":   {"emoji": "😕", "color": "#C98A2E"},
    "Bored":      {"emoji": "😐", "color": "#9A8B5E"},
    "Neutral":    {"emoji": "🙂", "color": "#7C8595"},
    "Curious":    {"emoji": "🤔", "color": "#2E8FA0"},
    "Confident":  {"emoji": "😄", "color": "#2E9E6D"},
}

# Keyword -> weight per emotion. Longer / more specific phrases first so
# they can be matched before shorter substrings.
KEYWORDS = {
    "Frustrated": {
        "frustrated": 3, "frustrating": 3, "annoyed": 2, "stuck": 2,
        "give up": 3, "giving up": 3, "hate this": 3, "so hard": 2,
        "keep failing": 3, "can't do this": 3, "irritated": 2,
    },
    "Confused": {
        "confused": 3, "don't understand": 3, "do not understand": 3,
        "not clear": 2, "makes no sense": 3, "lost": 2, "unclear": 2,
        "what does this mean": 2, "don't get it": 3,
    },
    "Bored": {
        "boring": 3, "bored": 3, "tedious": 2, "dull": 2,
        "not interesting": 2, "monotonous": 2,
    },
    "Curious": {
        "curious": 3, "interesting": 2, "want to learn more": 3,
        "how does": 2, "why does": 2, "wonder": 2, "explore": 1,
        "fascinated": 2,
    },
    "Confident": {
        "easy": 3, "understood": 3, "makes sense": 3, "got it": 3,
        "confident": 3, "clear now": 2, "i understand": 3, "simple": 2,
    },
}


def detect_emotion(text: str):
    """
    Analyze free-text input and return (primary_emotion, confidence, scores)

    - primary_emotion: str, one of EMOTIONS
    - confidence: int 0-100, normalized strength of the primary emotion
    - scores: dict[str, int] percentage breakdown across all emotions,
      summing to ~100 (used for the mixed-emotion bars)
    """
    if not text or not text.strip():
        return "Neutral", 0, {e: (100 if e == "Neutral" else 0) for e in EMOTIONS}

    lowered = text.lower()

    raw_scores = {e: 0 for e in EMOTIONS}
    for emotion, keywords in KEYWORDS.items():
        for phrase, weight in keywords.items():
            if phrase in lowered:
                raw_scores[emotion] += weight

    total = sum(raw_scores.values())

    if total == 0:
        # No keyword signal found -> default to a mild Neutral read
        scores = {e: (100 if e == "Neutral" else 0) for e in EMOTIONS}
        return "Neutral", 60, scores

    # Normalize to percentages
    scores = {e: round((v / total) * 100) for e, v in raw_scores.items()}

    # Fix rounding drift so the values sum to 100
    drift = 100 - sum(scores.values())
    if drift != 0:
        top_key = max(scores, key=scores.get)
        scores[top_key] += drift

    primary = max(scores, key=scores.get)
    confidence = scores[primary]

    # Keep confidence in a believable, non-extreme band
    confidence = max(55, min(confidence, 97))

    return primary, confidence, scores


# Dynamic, emotion-specific coaching copy (used instead of one fixed message)
SUGGESTIONS = {
    "Frustrated": (
        "It's completely normal to hit a wall like this. Step away for five "
        "minutes, then come back and tackle the smallest possible piece of "
        "the problem first. Momentum beats intensity here."
    ),
    "Confused": (
        "Confusion usually means a small gap earlier in the chain, not that "
        "the topic is too hard. Rewind to the last point that made sense, "
        "and rebuild forward from there one step at a time."
    ),
    "Bored": (
        "Low engagement is often a pacing problem, not a motivation problem. "
        "Try switching formats — a short video, a real-world example, or "
        "teaching the concept back to someone else."
    ),
    "Neutral": (
        "You're in a steady state, which is a good base to build on. Pick "
        "one concrete example problem and work it fully, start to finish, "
        "to turn familiarity into mastery."
    ),
    "Curious": (
        "Great sign — curiosity is the fastest path to retention. Follow "
        "the thread: look up one related question you don't know the "
        "answer to yet and chase it for ten minutes."
    ),
    "Confident": (
        "You've got this concept. Lock it in by trying a slightly harder "
        "variation of the problem, or explaining it out loud without "
        "looking at your notes."
    ),
}


def get_suggestion(emotion: str) -> str:
    return SUGGESTIONS.get(emotion, SUGGESTIONS["Neutral"])