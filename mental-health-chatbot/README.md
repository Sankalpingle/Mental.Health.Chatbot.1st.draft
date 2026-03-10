# Mental Health Support Chatbot

A rule-based chatbot that offers friendly mental wellness support. It detects emotional states (stress, anxiety, sadness) from text and provides coping suggestions, breathing exercises, and encouragement.

## ⚠️ Important Disclaimer

- **Not a medical diagnosis system** — provides general wellness advice only
- Does **not** replace professional help
- Shows emergency helpline message when severe distress is detected

## Features

- User-friendly web chat interface
- Emotion detection: Stress, Anxiety, Sadness, Normal mood
- Motivational messages, breathing exercises, relaxation tips
- Conversation history stored in SQLite
- Emergency helpline suggestion for crisis situations

## Project Modules

1. **User Interface** — Flask templates + HTML/CSS/JS
2. **Input Processing** — API route handling
3. **Emotion Detection Engine** — Keyword-based detection
4. **Response Generator** — Mapped responses per emotion
5. **Suggestion & Tips** — Breathing, relaxation, quotes
6. **Data Storage** — SQLite conversation history

## Setup & Run

1. Create virtual environment (optional but recommended):
   ```
   python -m venv venv
   venv\Scripts\activate
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the app:
   ```
   python app.py
   ```

4. Open in browser: http://127.0.0.1:5000

## Tech Stack

- Python 3
- Flask (web framework)
- SQLite (conversation storage)
- HTML, CSS, JavaScript (frontend)
