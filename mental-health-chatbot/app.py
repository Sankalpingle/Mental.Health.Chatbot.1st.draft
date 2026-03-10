"""
Mental Health Support Chatbot - Main Application
Flask web app with chat API
"""

import uuid
from flask import Flask, render_template, request, jsonify
from emotion_engine import detect_emotion, Emotion
from response_generator import get_response
from database import init_db, save_message, get_conversation_history

app = Flask(__name__)

# Initialize database on startup
init_db()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    """Handle chat messages and return bot response."""
    data = request.get_json()
    user_message = data.get("message", "").strip()
    session_id = data.get("session_id") or str(uuid.uuid4())

    if not user_message:
        return jsonify({"error": "Message cannot be empty"}), 400

    # Detect emotion
    emotion, confidence = detect_emotion(user_message)

    # Generate response
    response_data = get_response(emotion, user_message)

    # Build full bot message
    bot_message_parts = [response_data["message"]]
    if response_data.get("breathing_exercise"):
        bot_message_parts.append("\n\n" + response_data["breathing_exercise"])
    if response_data.get("suggestion"):
        bot_message_parts.append("\n\n💡 " + response_data["suggestion"])
    if response_data.get("quote"):
        bot_message_parts.append("\n\n✨ " + response_data["quote"])

    bot_message = "".join(bot_message_parts)

    # Save to conversation history
    save_message(session_id, "user", user_message)
    save_message(session_id, "bot", bot_message, emotion.value if emotion else None)

    return jsonify({
        "message": bot_message,
        "emotion": emotion.value if emotion else "normal",
        "session_id": session_id
    })


@app.route("/api/history/<session_id>")
def history(session_id):
    """Get conversation history for a session."""
    history_data = get_conversation_history(session_id)
    return jsonify({"history": history_data})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
