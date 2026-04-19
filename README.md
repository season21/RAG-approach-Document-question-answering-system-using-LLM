# RAG Q&A System

A Retrieval-Augmented Generation (RAG) based Question-Answering application built with Streamlit, LangChain, and Hugging Face models. This system allows users to upload or provide various document formats and ask questions about their content.

## Features

- **Multiple Input Formats**: Support for PDF, Text, DOCX, TXT files, and web links
- **Vector Storage**: Uses FAISS for efficient similarity search and retrieval
- **Advanced NLP**: Powered by Hugging Face embeddings and language models
- **Interactive UI**: Built with Streamlit for easy-to-use web interface
- **LLM Integration**: Uses Meta Llama 3 8B Instruct model for question answering

## Supported Input Types

- **Link**: Retrieve and process content from web URLs
- **PDF**: Upload and extract text from PDF files
- **Text**: Direct text input
- **DOCX**: Microsoft Word document files
- **TXT**: Plain text files

## Prerequisites

- Python 3.8 or higher
- Hugging Face API token (get it from [huggingface.co](https://huggingface.co/settings/tokens))
- pip package manager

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

**On Windows:**
```bash
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Create a `.env` file
Create a `.env` file in the project root directory and add your Hugging Face API key:
```
HUGGINGFACEHUB_API_KEY=your_huggingface_api_token_here
```

## Running the Application

### Start the Streamlit app
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Usage

1. **Select Input Type**: Choose from Link, PDF, Text, DOCX, or TXT
2. **Provide Input**: 
   - For Links: Enter multiple URLs
   - For Files: Upload the file
   - For Text: Type or paste the text
3. **Click "Proceed"**: Process the input and create vector store
4. **Ask Questions**: Enter your question about the uploaded content
5. **Click "Submit"**: Get AI-generated answers based on the content

## Project Structure

```
RAG-QA-System/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env                   # Example environment variables file
├── .gitignore            # Git ignore file
└── README.md             # Project documentation
```

## Dependencies

- **streamlit** (1.56.0): Web application framework
- **langchain** (1.2.15): LLM framework
- **langchain-community** (0.4.1): Community integrations
- **langchain-huggingface** (1.2.2): Hugging Face integration
- **langchain-core** (1.2.31): Core LangChain functionality
- **langchain-text-splitters** (1.1.2): Text chunking utilities
- **faiss-cpu** (1.13.2): Vector similarity search
- **sentence-transformers** (5.4.1): Embeddings model
- **python-dotenv** (1.2.2): Environment variable management
- **PyPDF2** (3.0.1): PDF processing
- **python-docx** (1.2.0): DOCX processing
- **numpy** (2.4.4): Numerical computing

## Environment Variables

Create a `.env` file in the root directory:

```env
HUGGINGFACEHUB_API_KEY=your_token_here
```

## Configuration

### Model Settings
- **Embeddings Model**: `sentence-transformers/all-mpnet-base-v2`
- **LLM Model**: `meta-llama/Meta-Llama-3-8B-Instruct`
- **Temperature**: 0.6 (controls randomness in responses)
- **Chunk Size**: 1000 characters
- **Chunk Overlap**: 100 characters

## Troubleshooting

### Issue: "HUGGINGFACEHUB_API_KEY environment variable is not set"
**Solution**: Ensure your `.env` file contains the correct API key and is in the project root directory.

### Issue: Models not loading
**Solution**: First run may take time to download models. Ensure you have stable internet and sufficient disk space.

### Issue: Out of memory errors
**Solution**: Reduce the chunk size in the code or process smaller documents.

## Performance Considerations

- Uses CPU-based FAISS for vector search (can be optimized with GPU)
- Model inference may be slow on CPU; consider using a GPU for faster responses
- First startup downloads required models (~5-10 GB)

## Future Enhancements

- [ ] GPU acceleration support
- [ ] Multi-language support
- [ ] Document persistence and caching
- [ ] Chat history
- [ ] Custom model selection
- [ ] Response streaming
- [ ] Batch processing

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Ritu Mishra

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

## Acknowledgments

- [LangChain](https://www.langchain.com/) - LLM framework
- [Streamlit](https://streamlit.io/) - Web framework
- [Hugging Face](https://huggingface.co/) - Models and APIs
- [FAISS](https://github.com/facebookresearch/faiss) - Vector similarity search
