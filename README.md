# RAG Q&A System

A Retrieval-Augmented Generation (RAG) based Question-Answering application built using **Streamlit, LangChain, Hugging Face, and FAISS**.

The application allows users to upload documents, provide text, or enter web URLs and ask questions based on the supplied content. It uses semantic search to retrieve relevant document chunks and a Hugging Face language model to generate contextual answers.

## Features

- **Multiple Input Formats:** Supports PDF, DOCX, TXT, plain text, and web URLs.
- **Document Processing:** Extracts text and splits it into smaller chunks for efficient retrieval.
- **Semantic Search:** Uses Hugging Face sentence embeddings to convert text into vector representations.
- **Vector Database:** Uses FAISS for efficient similarity search.
- **RAG Pipeline:** Retrieves relevant document chunks and passes them to the language model as context.
- **Hugging Face Integration:** Uses a Hugging Face Inference API model for answer generation.
- **Interactive Interface:** Built with Streamlit for a simple and user-friendly experience.
- **User-Supplied API Key:** Users can enter their own Hugging Face API token through the sidebar.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM Framework | LangChain |
| Embedding Model | sentence-transformers/all-MiniLM-L6-v2 |
| Language Model | Meta Llama 3 8B Instruct |
| Vector Store | FAISS |
| Model Provider | Hugging Face Inference API |
| Document Processing | PyPDF2, python-docx |
| Text Splitting | CharacterTextSplitter |

## Supported Input Types

The application supports the following input formats:

- **Link:** Enter web URLs to retrieve and process webpage content.
- **PDF:** Upload PDF documents and extract their text.
- **Text:** Enter or paste text directly into the application.
- **DOCX:** Upload Microsoft Word documents.
- **TXT:** Upload plain text files.

## How It Works

The application follows a Retrieval-Augmented Generation pipeline:

1. **Input Collection:** Users provide documents, text, or web URLs.
2. **Text Extraction:** The application extracts text from the provided source.
3. **Text Chunking:** Extracted text is divided into smaller chunks using `CharacterTextSplitter`.
4. **Embedding Generation:** Hugging Face embeddings convert text chunks into numerical vectors.
5. **Vector Storage:** FAISS stores the generated vectors for similarity search.
6. **Question Processing:** The user enters a question about the supplied content.
7. **Context Retrieval:** The retriever searches FAISS and retrieves the most relevant document chunks.
8. **Answer Generation:** The retrieved context and question are passed to the Hugging Face language model.
9. **Response Display:** The generated answer is displayed in the Streamlit interface.

## Architecture

```text
          User
           |
           v
      Streamlit UI
           |
           v
     Select Input Type
           |
     +-----+------+
     |            |
   PDF/DOCX     URL/Text/TXT
     |            |
     +-----+------+
           |
           v
      Text Extraction
           |
           v
       Text Splitting
           |
           v
    Hugging Face Embeddings
           |
           v
       FAISS Vector Store
           |
           v
       User Question
           |
           v
      Similarity Search
           |
           v
    Retrieve Relevant Chunks
           |
           v
    Hugging Face LLM API
           |
           v
     Generated Answer
```

## Prerequisites

Before running the application, install:

- Python 3.8 or higher
- pip package manager
- Git
- Internet connection
- Hugging Face account and an API token with access to an available inference provider/model

**Important:** Hugging Face Inference API usage may require purchased credits or an eligible subscription. Users should check their account's inference availability.

Get your API token here:

https://huggingface.co/settings/tokens

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/RAG-QA-System.git
cd RAG-QA-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser:

```text
http://localhost:8501
```

## Usage

1. Start the Streamlit application.
2. Enter your Hugging Face API token in the sidebar.
3. Select an input type: Link, PDF, Text, DOCX, or TXT.
4. Provide the required input.
5. Click **Proceed** to process the content and create the FAISS vector store.
6. Enter a question related to your uploaded or provided content.
7. Click **Submit** to generate an answer.
8. View the response in the application.

## Project Structure

```text
RAG-QA-System/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Project dependencies
├── .gitignore             # Git ignored files
└── README.md              # Project documentation
```

## Core Models and Configuration

### Embedding Model

```text
sentence-transformers/all-MiniLM-L6-v2
```

Used to generate 384-dimensional sentence embeddings for semantic similarity search.

### Language Model

```text
meta-llama/Meta-Llama-3-8B-Instruct
```

Used through the Hugging Face Inference API to generate answers using retrieved document context.

### RAG Configuration

| Parameter | Value |
|---|---|
| Chunk Size | 1000 characters |
| Chunk Overlap | 100 characters |
| Retriever Top K | 4 |
| Temperature | 0.6 |
| Maximum New Tokens | 512 |
| Embedding Device | CPU |

## Dependencies

The project uses the following main Python libraries:

- `streamlit`
- `langchain`
- `langchain-community`
- `langchain-core`
- `langchain-classic`
- `langchain-huggingface`
- `langchain-text-splitters`
- `faiss-cpu`
- `sentence-transformers`
- `python-dotenv`
- `PyPDF2`
- `python-docx`
- `numpy`

Install all dependencies using:

```bash
pip install -r requirements.txt
```

## API Key Security

- Users provide their own Hugging Face API token through the password-protected sidebar input.
- Do not hardcode API tokens in the source code.
- Never upload personal API tokens to GitHub.
- Each user is responsible for their own Hugging Face API usage and applicable charges.

## Troubleshooting

### 1. Hugging Face API Authentication Error

**Possible cause:** Invalid, expired, or insufficiently authorized API token.

**Solution:** Verify your token and ensure it has the required permissions.

### 2. Payment Required (HTTP 402)

**Possible cause:** Your Hugging Face account does not have sufficient inference credits or an eligible subscription.

**Solution:** Check your Hugging Face billing and Inference Providers access.

### 3. Model or Provider Not Available

**Possible cause:** The selected model is unavailable through the configured inference provider.

**Solution:** Check model availability and supported inference providers on Hugging Face.

### 4. Embedding Model Download Issues

**Possible cause:** Internet connectivity problems or insufficient disk space.

**Solution:** Check your internet connection and allow the embedding model to download.

### 5. Out of Memory Errors

**Possible cause:** Processing large documents or multiple files.

**Solution:** Try smaller documents and review the chunking configuration.

## Future Enhancements

- [ ] Chat history and conversational memory
- [ ] Persistent vector database storage
- [ ] Multiple document uploads
- [ ] Custom embedding and LLM selection
- [ ] GPU acceleration
- [ ] Multi-language document support
- [ ] Response streaming
- [ ] Source document citations
- [ ] Improved document processing and validation
- [ ] Deployment on Streamlit Community Cloud

## Contributing

Contributions are welcome!

If you have suggestions, improvements, or find any issues, feel free to open an issue or submit a pull request.

## License

This project is licensed under the MIT License.

## Author

**Ritu Mishra**

## Acknowledgments

- [LangChain](https://www.langchain.com/) – Framework for building LLM applications.
- [Streamlit](https://streamlit.io/) – Framework for building interactive web applications.
- [Hugging Face](https://huggingface.co/) – Embedding models and language model inference.
- [FAISS](https://github.com/facebookresearch/faiss) – Efficient vector similarity search.