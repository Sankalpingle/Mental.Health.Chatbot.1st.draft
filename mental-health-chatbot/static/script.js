const chatForm = document.getElementById('chat-form');
const userInput = document.getElementById('user-input');
const chatMessages = document.getElementById('chat-messages');
const sendBtn = document.getElementById('send-btn');

let sessionId = localStorage.getItem('chat_session_id') || generateSessionId();
localStorage.setItem('chat_session_id', sessionId);

function generateSessionId() {
    return 'sess_' + Date.now() + '_' + Math.random().toString(36).slice(2);
}

function addMessage(content, role) {
    const msg = document.createElement('div');
    msg.className = `message ${role}-message`;
    msg.innerHTML = `
        <div class="avatar">${role === 'user' ? '👤' : '💙'}</div>
        <div class="bubble">
            <p>${escapeHtml(content)}</p>
        </div>
    `;
    chatMessages.appendChild(msg);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML.replace(/\n/g, '<br>');
}

async function sendMessage(e) {
    e.preventDefault();
    const message = userInput.value.trim();
    if (!message) return;

    addMessage(message, 'user');
    userInput.value = '';
    sendBtn.disabled = true;

    try {
        const res = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                message,
                session_id: sessionId
            })
        });

        const data = await res.json();
        if (res.ok) {
            addMessage(data.message, 'bot');
        } else {
            addMessage('Sorry, something went wrong. Please try again.', 'bot');
        }
    } catch (err) {
        addMessage('Unable to connect. Please check your connection and try again.', 'bot');
    }

    sendBtn.disabled = false;
}

chatForm.addEventListener('submit', sendMessage);
