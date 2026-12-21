import { useState } from "react";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([
    {
      role: "bot",
      text: "Hello! 👋 I'm NovaShop's AI support assistant. How can I help you today?",
    },
  ]);
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!message.trim() || loading) {
      return;
    }

    const userMessage = message.trim();

    // Show user's message immediately
    setMessages((previousMessages) => [
      ...previousMessages,
      {
        role: "user",
        text: userMessage,
      },
    ]);

    setMessage("");
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: userMessage,
        }),
      });

      if (!response.ok) {
        throw new Error(`Backend returned ${response.status}`);
      }

      const data = await response.json();

      setMessages((previousMessages) => [
        ...previousMessages,
        {
          role: "bot",
          text: data.response,
        },
      ]);
    } catch (error) {
  console.error("Error communicating with backend:", error);

  setMessages((previousMessages) => [
    ...previousMessages,
    {
      role: "bot",
      text: "Sorry, something went wrong while processing your request. Please try again later.",
    },
  ]);
} finally {
      setLoading(false);
    }
  };

  const handleKeyDown = (event) => {
    if (event.key === "Enter") {
      sendMessage();
    }
  };

  return (
    <div className="app">
      <header className="header">
        <div>
          <h1>NovaShop AI</h1>
          <p>AI Customer Support Agent</p>
        </div>

        <div className="status">
          <span className="status-dot"></span>
          Online
        </div>
      </header>

      <main className="chat-container">
        <div className="welcome">
          <div className="bot-icon">🤖</div>

          <h2>How can I help you?</h2>

          <p>
            Ask me about orders, refunds, shipping, products, or NovaShop
            policies.
          </p>
        </div>

        <div className="messages">
          {messages.map((chatMessage, index) => (
            <div
              key={index}
              className={`message ${
                chatMessage.role === "user"
                  ? "user-message"
                  : "bot-message"
              }`}
            >
              {chatMessage.text}
            </div>
          ))}

          {loading && (
            <div className="message bot-message">
              Thinking...
            </div>
          )}
        </div>

        <div className="input-area">
          <input
            type="text"
            placeholder="Ask about your order, refund, shipping..."
            value={message}
            onChange={(event) => setMessage(event.target.value)}
            onKeyDown={handleKeyDown}
            disabled={loading}
          />

          <button onClick={sendMessage} disabled={loading}>
            {loading ? "..." : "Send"}
          </button>
        </div>
      </main>
    </div>
  );
}

export default App;