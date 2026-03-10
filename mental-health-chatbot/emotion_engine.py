"""
Emotion Detection Engine
Keyword-based detection for: Stress, Anxiety, Sadness, Normal mood
"""

import re
from enum import Enum


class Emotion(Enum):
    STRESS = "stress"
    ANXIETY = "anxiety"
    SADNESS = "sadness"
    NORMAL = "normal"
    EMERGENCY = "emergency"  # Severe distress - trigger helpline


# Keyword mappings for emotion detection
EMOTION_KEYWORDS = {
    Emotion.STRESS: [
        "stress", "stressed", "stressing", "tired", "exhausted", "pressure",
        "pressured", "overwhelmed", "burnt", "burnout", "deadline", "deadlines",
        "overloaded", "workload", "exams", "exam", "study", "studying"
    ],
    Emotion.ANXIETY: [
        "anxious", "anxiety", "worry", "worried", "fear", "afraid", "panic",
        "panicking", "nervous", "scared", "restless", "uneasy", "tense",
        "frightened", "terror", "dread"
    ],
    Emotion.SADNESS: [
        "sad", "sadness", "lonely", "loneliness", "depressed", "depression",
        "down", "miserable", "hopeless", "crying", "tears", "empty",
        "grief", "grieving", "heartbroken", "blue", "unhappy"
    ],
    Emotion.EMERGENCY: [
        "suicide", "suicidal", "kill myself", "end my life", "want to die",
        "hurt myself", "self harm", "no reason to live", "better off dead"
    ]
}


def detect_emotion(text: str) -> "tuple[Emotion, float]":
    """
    Detect emotion from user text using keyword matching.
    Returns (Emotion, confidence_score 0-1)
    """
    if not text or not text.strip():
        return Emotion.NORMAL, 0.0

    text_lower = text.lower().strip()
    # Remove punctuation for better matching
    text_clean = re.sub(r'[^\w\s]', ' ', text_lower)
    words = set(text_clean.split())

    scores = {}

    # Check EMERGENCY first (highest priority)
    for keyword in EMOTION_KEYWORDS[Emotion.EMERGENCY]:
        if keyword in text_lower:
            return Emotion.EMERGENCY, 1.0

    # Score other emotions
    for emotion, keywords in EMOTION_KEYWORDS.items():
        if emotion == Emotion.EMERGENCY:
            continue
        count = sum(1 for kw in keywords if kw in text_lower or kw in words)
        if count > 0:
            scores[emotion] = min(count * 0.3, 1.0)  # Cap at 1.0

    if not scores:
        return Emotion.NORMAL, 0.5

    # Return emotion with highest score
    best_emotion = max(scores, key=scores.get)
    confidence = min(scores[best_emotion] + 0.2, 1.0)
    return best_emotion, confidence
