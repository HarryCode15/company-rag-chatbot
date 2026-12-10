
import { useState } from "react";
import { uploadDocument } from "../services/api";

function DocumentUpload() {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState("");

  const handleUpload = async () => {
    if (!file) return;

    try {
      setStatus("Uploading and processing...");

      const result = await uploadDocument(file);

      setStatus(
        `${result.filename} uploaded successfully. ${result.stored_chunks} chunks stored.`
      );

      setFile(null);
    } catch (error) {
      setStatus(
        error.response?.data?.detail || "Upload failed"
      );
    }
  };

  return (
    <div className="upload-section">
      <h3>Knowledge Base</h3>

      <input
        type="file"
        accept=".pdf,.docx,.txt"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button onClick={handleUpload} disabled={!file}>
        Upload Document
      </button>

      <p>{status}</p>
    </div>
  );
}

export default DocumentUpload;
