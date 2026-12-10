
import { useState } from "react";
import { sendMessage } from "../services/api";

function ChatWindow() {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [conversationId, setConversationId] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!question.trim() || loading) return;

    const currentQuestion = question;

    setMessages((prev) => [
      ...prev,
      { role: "user", content: currentQuestion },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const result = await sendMessage(
        currentQuestion,
        conversationId
      );

      setConversationId(result.conversation_id);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: result.answer,
          sources: result.sources,
        },
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: error.response?.data?.detail || "Something went wrong.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-section">
      <h2>Company AI Assistant</h2>

      <div className="messages">
        {messages.map((message, index) => (
          <div key={index} className={`message ${message.role}`}>
            <strong>{message.role === "user" ? "You" : "Assistant"}</strong>
            <p>{message.content}</p>

            {message.sources?.length > 0 && (
              <small>
                Sources: {message.sources.map(s => s.filename).join(", ")}
              </small>
            )}
          </div>
        ))}

        {loading && <p>Assistant is thinking...</p>}
      </div>

      <div className="chat-input">
        <input
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
          placeholder="Ask something about the company..."
        />

        <button onClick={handleSend} disabled={loading || !question.trim()}>
          Send
        </button>
      </div>
    </div>
  );
}

export default ChatWindow;
