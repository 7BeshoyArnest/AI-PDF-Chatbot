# AI-Powered PDF Chatbot

An AI-powered conversational chatbot that answers questions based on uploaded PDF documents using Retrieval-Augmented Generation (RAG).

The application allows users to upload PDF files, ask questions about their content, and receive AI-generated answers with source document references.

## Features

- **Interactive Chat Interface:** A simple and clean interface for asking questions and receiving answers.
- **PDF Upload:** Upload PDF documents to build a knowledge base.
- **Retrieval-Augmented Generation (RAG):** Retrieve relevant information from uploaded documents before generating answers.
- **AI-Powered Responses:** Uses Google's Gemini API to generate natural language responses.
- **Conversation Context:** Passes previous conversation history to help the chatbot understand follow-up questions.
- **Source References:** Displays the source PDF used to generate an answer.
- **Reliable Fallback Responses:** The chatbot indicates when the requested information cannot be found in the uploaded documents.

## Technologies Used

### Backend
- Python
- FastAPI
- Google Gemini API
- ChromaDB
- PyMuPDF
- Pydantic

### Frontend
- React
- Vite
- JavaScript
- Axios
- CSS

## Architecture

The project follows a simple client-server architecture with a RAG pipeline.

1. **PDF Upload:** The user uploads a PDF through the React interface.
2. **Text Extraction:** The FastAPI backend extracts text from the PDF using PyMuPDF.
3. **Text Chunking:** The extracted text is divided into smaller overlapping chunks.
4. **Vector Storage:** The chunks and their metadata are stored in ChromaDB.
5. **Question Processing:** The user submits a question through the chat interface.
6. **Information Retrieval:** ChromaDB retrieves relevant chunks from the uploaded documents.
7. **Answer Generation:** The retrieved context and conversation history are passed to the Gemini API.
8. **Response Display:** The generated answer and source document names are returned to the frontend and displayed to the user.

## Project Structure

```text
AI-PDF-Chatbot/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── chat.py
│   │   │   └── documents.py
│   │   │
│   │   ├── core/
│   │   │   └── config.py
│   │   │
│   │   ├── models/
│   │   │   └── chat.py
│   │   │
│   │   └── services/
│   │       ├── chunking_service.py
│   │       ├── llm_service.py
│   │       ├── pdf_service.py
│   │       ├── prompt_service.py
│   │       ├── rag_service.py
│   │       └── vector_service.py
│   │
│   ├── data/
│   ├── requirements.txt
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── services/
│   │   │   ├── chatService.js
│   │   │   └── documentService.js
│   │   ├── App.jsx
│   │   └── App.css
│   │
│   ├── package.json
│   └── vite.config.js
│
├── sample_documents
├── Demo_Video
├── .gitignore
└── README.md
```

## Prerequisites

Before running the project, make sure you have:

- Python 3.11 or later
- Node.js and npm
- A Google Gemini API key

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/7BeshoyArnest/AI-PDF-Chatbot.git
cd AI-PDF-Chatbot
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a Python virtual environment:

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the `backend` directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your actual Gemini API key.

Start the backend server:

```bash
uvicorn main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 3. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the application in your browser using the local URL displayed by Vite, usually:

```text
http://localhost:5173
```

## How to Use

1. Start both the backend and frontend servers.
2. Open the chatbot in your browser.
3. Upload a PDF document.
4. Wait for the upload confirmation.
5. Ask questions related to the uploaded document.
6. Read the AI-generated answer and check the displayed source document.
7. Try asking follow-up questions to test conversation context.

## Environment Variables

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | API key used to access Google's Gemini API |

**Security:** Never commit your `.env` file or expose your API key publicly.

## Future Improvements

- Support multiple PDF documents.
- Improve follow-up question retrieval.
- Add conversation persistence.
- Support additional document formats.

## Author

Developed as an AI-powered chatbot project demonstrating PDF-based Retrieval-Augmented Generation (RAG), LLM integration, and full-stack application development.
