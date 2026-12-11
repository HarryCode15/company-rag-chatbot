import { useState, useRef, useEffect } from "react";
import { sendMessage } from "../services/api";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

function ChatWindow() {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [conversationId, setConversationId] = useState(null);
  const [loading, setLoading] = useState(false);

  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  const handleSend = async () => {
    if (!question.trim() || loading) return;

    const currentQuestion = question.trim();

    setMessages((prev) => [
      ...prev,
      { role: "user", content: currentQuestion },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const result = await sendMessage(currentQuestion, conversationId);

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
          content:
            error.response?.data?.detail ||
            "Something went wrong. Please try again.",
        },
      ]);
    } finally {
      setLoading(false);
      inputRef.current?.focus();
    }
  };

  const handleSuggestion = (text) => {
    setQuestion(text);
    inputRef.current?.focus();
  };

  const suggestions = [
    {
      icon: "🔍",
      title: "Summarize a paper",
      description: "Give me the key findings and conclusions.",
      prompt: "Summarize the research paper and highlight its key findings.",
    },
    {
      icon: "💡",
      title: "Explain a concept",
      description: "Break down complex topics into simple terms.",
      prompt: "Explain the main concepts discussed in the research paper.",
    },
    {
      icon: "📊",
      title: "Research methodology",
      description: "Understand the methods and experiments used.",
      prompt: "Explain the research methodology used in the paper.",
    },
    {
      icon: "🎯",
      title: "Key contributions",
      description: "Identify the paper's main contributions.",
      prompt: "What are the main contributions of this research paper?",
    },
  ];

  return (
    <div className="chat-section">
      <div className="chat-messages">
        {messages.length === 0 ? (
          <div className="welcome-screen">
            <div className="welcome-icon">✦</div>

            <span className="welcome-label">YOUR RESEARCH ASSISTANT</span>

            <h1>
              Understand research.
              <br />
              <span>Discover insights.</span>
            </h1>

            <p className="welcome-description">
              Ask questions about your research papers, explore complex
              concepts, and uncover meaningful insights from your documents.
            </p>

            <div className="suggestion-grid">
              {suggestions.map((item) => (
                <button
                  key={item.title}
                  className="suggestion-card"
                  onClick={() => handleSuggestion(item.prompt)}
                >
                  <span className="suggestion-icon">{item.icon}</span>
                  <strong>{item.title}</strong>
                  <span>{item.description}</span>
                </button>
              ))}
            </div>
          </div>
        ) : (
          <div className="message-list">
            {messages.map((message, index) => (
              <div key={index} className={`message-row ${message.role}`}>
                {message.role === "assistant" && (
                  <div className="assistant-avatar">✦</div>
                )}

                <div className="message-content">
                  <div className="message-author">
                    {message.role === "user" ? "You 🧐" : "Research AI 😎"}
                  </div>

                  <div className={`message-bubble ${message.role}`}>
                    <div className="markdown-content">
                      <ReactMarkdown remarkPlugins={[remarkGfm]}>
                        {message.content}
                      </ReactMarkdown>
                    </div>
                  </div>

                  {message.sources?.length > 0 && (
                    <div className="source-section">
                      <div className="source-heading">
                        <span>📄</span>
                        Referenced papers
                      </div>

                      <div className="source-list">
                        {message.sources.map((source, sourceIndex) => (
                          <div
                            className="source-chip"
                            key={`${source.filename}-${sourceIndex}`}
                          >
                            <span>PDF</span>
                            {source.filename}
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>

                {message.role === "user" && (
                  <div className="user-avatar">Y</div>
                )}
              </div>
            ))}

            {loading && (
              <div className="message-row assistant">
                <div className="assistant-avatar">✦</div>
                <div className="message-content">
                  <div className="message-author">Research AI</div>
                  <div className="typing-indicator">
                    <span></span>
                    <span></span>
                    <span></span>
                    <small>Analyzing your research...</small>
                  </div>
                </div>
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>
        )}
      </div>

      <div className="chat-composer">
        <div className="composer-box">
          <textarea
            ref={inputRef}
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                handleSend();
              }
            }}
            placeholder="Ask anything about your research papers..."
            rows={1}
          />
          <button
            className="send-button"
            onClick={handleSend}
            disabled={loading || !question.trim()}
            aria-label="Send message"
          >
            ↑
          </button>
        </div>

        <p className="composer-disclaimer">
          Research AI can make mistakes. Verify important information against
          the original papers.
        </p>
      </div>
    </div>
  );
}

export default ChatWindow;
