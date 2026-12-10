
import DocumentUpload from "./components/DocumentUpload";
import ChatWindow from "./components/ChatWindow";
import "./App.css";

function App() {
  return (
    <div className="app">
      <aside className="sidebar">
        <h2>Company RAG</h2>
        <DocumentUpload />
      </aside>

      <main className="main-content">
        <ChatWindow />
      </main>
    </div>
  );
}

export default App;
