
import DocumentUpload from "./components/DocumentUpload";
import ChatWindow from "./components/ChatWindow";
import "./App.css";

function App() {
  return (
    <div className="app">
      <aside className="sidebar">
        <div className="brand">
          <div>
            <h2>Research<span>AI</span></h2>
            <p>Research Assistant</p>
          </div>
        </div>

        <div className="sidebar-section">
          <DocumentUpload />
        </div>

        <div className="sidebar-footer">
          <div className="status-indicator"></div>
          <div>
            <p>Local AI environment</p>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <h3>Research Assistant</h3>
          </div>

          <div className="topbar-status">
            <span className="status-indicator"></span>
            Local workspace
          </div>
        </header>

        <section className="chat-area">
          <ChatWindow />
        </section>
      </main>
    </div>
  );
}

export default App;
