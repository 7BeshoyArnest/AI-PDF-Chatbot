
import { useState } from "react";
import { sendMessage } from "./services/chatService";
import { uploadPDF } from "./services/documentService";
import "./App.css";

function App() {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);

  const [uploading, setUploading] = useState(false);
  const [uploadedFile, setUploadedFile] = useState(null);
  const [uploadMessage, setUploadMessage] = useState("");

  const handleFileUpload = async (e) => {
    const file = e.target.files[0];

    if (!file) return;

    if (!file.name.toLowerCase().endsWith(".pdf")) {
      setUploadMessage("Please select a PDF file.");
      e.target.value = "";
      return;
    }

    setUploading(true);
    setUploadMessage("");

    try {
      const data = await uploadPDF(file);

      setUploadedFile(data.filename);
      setUploadMessage(data.message);
    } catch (error) {
      console.error("Upload error:", error);

      setUploadMessage(
        error.response?.data?.detail ||
          "Failed to upload PDF. Please try again."
      );
    } finally {
      setUploading(false);
      e.target.value = "";
    }
  };

  const handleSendMessage = async (e) => {
    e.preventDefault();

    const userQuestion = question.trim();

    if (!userQuestion || loading) return;

    const conversationHistory = messages
      .map(
        (message) =>
          `${message.role === "user" ? "User" : "Assistant"}: ${message.content}`
      )
      .join("\n");

    setMessages((previous) => [
      ...previous,
      { role: "user", content: userQuestion },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const data = await sendMessage(
        userQuestion,
        conversationHistory
      );

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: data.answer,
          sources: data.sources || [],
        },
      ]);
    } catch (error) {
      console.error("Chat error:", error);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content:
              error.response?.data?.detail ||
              "Something went wrong. Please try again.",
          sources: [],
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>AI PDF Chatbot</h1>
        <p>Ask questions about your uploaded documents</p>
      </header>

      <main className="chat-container">
        <div className="messages">
          {messages.length === 0 && (
            <div className="welcome-message">
              <h2>Welcome!</h2>
              <p>Ask me anything about your PDF documents.</p>
            </div>
          )}

          {messages.map((message, index) => (
            <div
              key={index}
              className={`message ${message.role}`}
            >
              <strong>
                {message.role === "user" ? "You" : "Assistant"}
              </strong>

              <p>{message.content}</p>

              {message.sources?.length > 0 && (
                <div className="sources">
                  <strong>Sources:</strong>
                  {message.sources.map((source, sourceIndex) => (
                    <span key={sourceIndex}>{source}</span>
                  ))}
                </div>
              )}
            </div>
          ))}

          {loading && (
            <div className="message assistant">
              <strong>Assistant</strong>
              <p>Thinking...</p>
            </div>
          )}
        </div>

        <div className="upload-section">
          <label htmlFor="pdf-upload">Upload a PDF document</label>

          <input
            id="pdf-upload"
            type="file"
            accept=".pdf,application/pdf"
            onChange={handleFileUpload}
            disabled={uploading}
          />

          {uploading && <p>Uploading PDF...</p>}

          {uploadMessage && <p>{uploadMessage}</p>}

          {uploadedFile && <p>Uploaded file: {uploadedFile}</p>}
        </div>

        <form className="chat-form" onSubmit={handleSendMessage}>
          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Ask a question about your PDF..."
            disabled={loading}
          />

          <button type="submit" disabled={loading || !question.trim()}>
            Send
          </button>
        </form>
      </main>
    </div>
  );
}

export default App;
