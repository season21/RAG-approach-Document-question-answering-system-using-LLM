import streamlit as st

import os
from io import BytesIO
from docx import Document

from langchain_community.document_loaders import WebBaseLoader
from PyPDF2 import PdfReader
#from langchain_community.chains import RetrievalQA
from langchain_text_splitters import CharacterTextSplitter
#from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from langchain_huggingface import HuggingFaceEndpoint
from streamlit.runtime.uploaded_file_manager import UploadedFile
from langchain_classic.chains.retrieval import create_retrieval_chain
from langchain_classic.chains.combine_documents.stuff import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

from dotenv import load_dotenv
import os

load_dotenv()

#huggingface_api_key = os.getenv("HUGGINGFACEHUB_API_KEY")

# Retrieve the Hugging Face Hub API token from environment variable

#if not huggingface_api_key:
#    raise ValueError("HUGGINGFACEHUB_API_KEY environment variable is not set")

def process_input(input_type, input_data):
    """Processes different input types and returns a vectorstore."""
    loader = None
    if input_type == "Link":
        # Handle both single URL and list of URLs
        if isinstance(input_data, list):
            documents = []
            for url in input_data:
                if url.strip():  # Only load non-empty URLs
                    loader = WebBaseLoader(url)
                    documents.extend(loader.load())
        else:
            loader = WebBaseLoader(input_data)
            documents = loader.load()
    elif input_type == "PDF":
        if isinstance(input_data, BytesIO):
            pdf_reader = PdfReader(input_data)
        elif isinstance(input_data, UploadedFile):
            pdf_reader = PdfReader(BytesIO(input_data.read()))
        else:
            raise ValueError("Invalid input data for PDF")
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
        documents = text
    elif input_type == "Text":
        if isinstance(input_data, str):
            documents = input_data  # Input is already a text string
        else:
            raise ValueError("Expected a string for 'Text' input type.")
    elif input_type == "DOCX":
        if isinstance(input_data, BytesIO):
            doc = Document(input_data)
        elif isinstance(input_data, UploadedFile):
            doc = Document(BytesIO(input_data.read()))
        else:
            raise ValueError("Invalid input data for DOCX")
        text = "\n".join([para.text for para in doc.paragraphs])
        documents = text
    elif input_type == "TXT":
        if isinstance(input_data, BytesIO):
            text = input_data.read().decode('utf-8')
        elif isinstance(input_data, UploadedFile):
            text = str(input_data.read().decode('utf-8'))
        else:
            raise ValueError("Invalid input data for TXT")
        documents = text
    else:
        raise ValueError("Unsupported input type")
    
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    if input_type == "Link":
        texts = text_splitter.split_documents(documents)
        texts = [ str(doc.page_content) for doc in texts ]  # Access page_content from each Document 
    else:
        texts = text_splitter.split_text(documents)

    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    model_kwargs = {'device': 'cpu'}
    encode_kwargs = {'normalize_embeddings': False}

    hf_embeddings = HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs=model_kwargs,
        encode_kwargs=encode_kwargs
    )
    # Create FAISS index
    vector_store = FAISS.from_texts(
    texts=texts,
    embedding=hf_embeddings
    )
    return vector_store

def answer_question(vectorstore, query, huggingface_api_key):
    """Answers a question based on the provided vectorstore."""
    llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Meta-Llama-3-8B-Instruct",
    huggingfacehub_api_token=huggingface_api_key,
    task="text-generation",
    max_new_tokens=512,
    temperature=0.6,
    do_sample=True
)
    
    system_prompt = """
You are an intelligent document question-answering assistant.

Answer the user's question using only the retrieved context.

Instructions:
1. Do not make up information.
2. If the answer is not present in the context,
   say that you don't know.
3. Give clear and concise answers.

Context:
{context}

Question:
{input}

Answer:
"""
    prompt = ChatPromptTemplate.from_template(system_prompt)
    
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    retriever = vectorstore.as_retriever(
    search_kwargs={"k": 4}
    )
    rag_chain = create_retrieval_chain(
    retriever,
    question_answer_chain
    )
    
    answer = rag_chain.invoke({"input": query})
    return answer["answer"]

def main():
    st.title("RAG Q&A App")
    huggingface_api_key = st.sidebar.text_input(
    "Enter Hugging Face API Key",
    type="password"
)
    input_type = st.selectbox("Input Type", ["Link", "PDF", "Text", "DOCX", "TXT"])
    if input_type == "Link":
        number_input = st.number_input(min_value=1, max_value=20, step=1, label = "Enter the number of Links")
        input_data = []
        for i in range(number_input):
            url = st.sidebar.text_input(f"URL {i+1}")
            input_data.append(url)
    elif input_type == "Text":
        input_data = st.text_input("Enter the text")
    elif input_type == 'PDF':
        input_data = st.file_uploader("Upload a PDF file", type=["pdf"])
    elif input_type == 'TXT':
        input_data = st.file_uploader("Upload a text file", type=['txt'])
    elif input_type == 'DOCX':
        input_data = st.file_uploader("Upload a DOCX file", type=[ 'docx'])
    if st.button("Proceed"):
        # st.write(process_input(input_type, input_data))
        vectorstore = process_input(input_type, input_data)
        st.session_state["vectorstore"] = vectorstore
    if "vectorstore" in st.session_state:
        query = st.text_input("Ask your question")
        if st.button("Submit"):

            if not huggingface_api_key:
                st.error("Please enter your Hugging Face API key.")

            elif not query.strip():
                st.warning("Please enter a question.")

            else:
                with st.spinner("Generating answer..."):
                    answer = answer_question(
                        st.session_state["vectorstore"],
                        query,
                        huggingface_api_key
                    )

                st.write(answer)

if __name__ == "__main__":
    main()






