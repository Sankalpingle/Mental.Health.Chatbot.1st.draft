"""
Response Generator & Suggestion Module
Provides motivational messages, breathing exercises, relaxation tips
"""

import random
from emotion_engine import Emotion


# Breathing exercise instructions
BREATHING_EXERCISES = [
    "Let's try a simple 4-4-4 breathing exercise. Inhale slowly for 4 seconds, hold for 4 seconds, then exhale for 4 seconds. Repeat 3-4 times. You've got this! 💙",
    "Box breathing: Breathe in for 4 counts, hold 4, breathe out 4, hold 4. This can help calm your nervous system. Try 3 cycles.",
    "Take a deep breath in... and slowly release. Focus only on your breath. With each exhale, feel the tension leaving your body."
]

# Motivational quotes
MOTIVATIONAL_QUOTES = [
    "You are stronger than you think. Every small step counts. 🌟",
    "It's okay to not be okay. What matters is that you're trying. 💪",
    "Today might be tough, but so are you. Keep going!",
    "Progress, not perfection. You're doing great by simply being here.",
    "This feeling will pass. Hold on. Brighter days are ahead. ☀️"
]

# Relaxation tips
RELAXATION_TIPS = [
    "Try stepping away for 5 minutes: stretch, get some water, or look out a window.",
    "Listening to calm music can help. Try lo-fi, nature sounds, or classical.",
    "Write down 3 things you're grateful for today. It can shift your perspective.",
    "A short walk, even around the room, can help reset your mind.",
    "Progressive muscle relaxation: tense each muscle group for 5 sec, then release."
]

# Stress-specific responses
STRESS_RESPONSES = [
    "I'm sorry you're feeling stressed. Remember to take short breaks—your mind needs rest too.",
    "Stress is tough. Let's focus on one small thing you can control right now.",
    "It's okay to pause. You don't have to do everything at once."
]

# Anxiety-specific responses
ANXIETY_RESPONSES = [
    "Anxiety can be overwhelming. Try grounding: name 5 things you can see, 4 you can touch, 3 you can hear.",
    "I hear you. Anxiety is hard. Remember—thoughts are not facts. You're safe in this moment.",
    "When anxiety rises, slow breathing helps. Would you like to try a breathing exercise?"
]

# Sadness-specific responses
SADNESS_RESPONSES = [
    "I'm sorry you're going through this. It's okay to feel sad—your feelings are valid.",
    "You don't have to face this alone. Reaching out is a brave step.",
    "Sadness can feel heavy. Be gentle with yourself today."
]

# Emergency helpline message
EMERGENCY_MESSAGE = (
    "If you're feeling overwhelmed or in crisis, please reach out to a trusted person or a helpline:\n\n"
    "🆘 India: 080-46110007 (NIMHANS) | 022-25521111 (iCall)\n"
    "🆘 General: Please talk to someone you trust or contact your local mental health helpline.\n\n"
    "You matter. Your life matters. Help is available."
)

# Greeting responses
GREETINGS = [
    "Hello! I'm here to listen. How are you feeling today? 💙",
    "Hi there! Welcome. You can share what's on your mind—no judgment. How can I help?",
    "Hey! Good to see you. How are you doing today?"
]

# Normal/neutral responses
NORMAL_RESPONSES = [
    "That's good to hear! Remember to take care of yourself—rest, eat well, and stay connected. 🌟",
    "Glad you're doing okay! If you ever need to talk, I'm here. Small habits like short walks help too.",
    "Thanks for sharing. Keep nurturing your mental wellness. I'm here whenever you need."
]


def get_response(emotion: Emotion, user_text: str) -> dict:
    """
    Generate bot response based on detected emotion.
    Returns dict with: message, suggestion, breathing_exercise, quote
    """
    user_lower = user_text.lower().strip()

    # Emergency - highest priority
    if emotion == Emotion.EMERGENCY:
        return {
            "message": "I'm really concerned about what you've shared. Please know that you're not alone, and help is available.",
            "suggestion": EMERGENCY_MESSAGE,
            "breathing_exercise": None,
            "quote": "You matter. Reach out—someone cares."
        }

    # Greeting detection
    if any(w in user_lower for w in ["hi", "hello", "hey", "good morning", "good evening"]):
        if len(user_lower.split()) <= 3:
            return {
                "message": random.choice(GREETINGS),
                "suggestion": None,
                "breathing_exercise": None,
                "quote": None
            }

    # Emotion-based responses
    if emotion == Emotion.STRESS:
        return {
            "message": random.choice(STRESS_RESPONSES),
            "suggestion": random.choice(RELAXATION_TIPS),
            "breathing_exercise": random.choice(BREATHING_EXERCISES),
            "quote": random.choice(MOTIVATIONAL_QUOTES)
        }

    if emotion == Emotion.ANXIETY:
        return {
            "message": random.choice(ANXIETY_RESPONSES),
            "suggestion": random.choice(RELAXATION_TIPS),
            "breathing_exercise": random.choice(BREATHING_EXERCISES),
            "quote": random.choice(MOTIVATIONAL_QUOTES)
        }

    if emotion == Emotion.SADNESS:
        return {
            "message": random.choice(SADNESS_RESPONSES),
            "suggestion": random.choice(RELAXATION_TIPS),
            "breathing_exercise": random.choice(BREATHING_EXERCISES),
            "quote": random.choice(MOTIVATIONAL_QUOTES)
        }

    # Normal / default
    return {
        "message": random.choice(NORMAL_RESPONSES),
        "suggestion": None,
        "breathing_exercise": None,
        "quote": random.choice(MOTIVATIONAL_QUOTES)
    }
