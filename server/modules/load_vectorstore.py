import os
from pathlib import Path
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceBgeEmbeddings  # Fixed Import
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

PERSIST_DIR = "./chroma_store"
UPLOAD_DIR = "./uploaded_pdfs"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def load_vectorstore(uploaded_files):
    file_paths = []
    
    # 1. Save uploaded files to disk
    for file in uploaded_files:
        save_path = Path(UPLOAD_DIR) / file.name  # Changed file.filename to file.name for Streamlit
        with open(save_path, "wb") as f:
            f.write(file.getvalue())  # Changed file.file.read() to file.getvalue() for Streamlit
        file_paths.append(str(save_path))

    # 2. Load and Split Documents
    docs = []
    for path in file_paths:
        loader = PyPDFLoader(path) # Fixed Typo: pyPDFLoader -> PyPDFLoader
        docs.extend(loader.load())
    
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks = splitter.split_documents(docs) # Fixed Typo: rext -> chunks

    # 3. Initialize Embeddings
    embeddings = HuggingFaceBgeEmbeddings(model_name="all-MiniLM-L6-v2") # Changed to L6 (Faster) or keep L12

    # 4. Check if Vector Store exists
    if os.path.exists(PERSIST_DIR) and os.listdir(PERSIST_DIR):
        # If it exists, load it and add the new documents
        vectorstore = Chroma(persist_directory=PERSIST_DIR, embedding_function=embeddings)
        if chunks:
            vectorstore.add_documents(chunks)
            vectorstore.persist() # Save updates
    else:
        # If it doesn't exist, create it from scratch
        vectorstore = Chroma.from_documents(
            documents=chunks, 
            embedding=embeddings, 
            persist_directory=PERSIST_DIR
        )
        vectorstore.persist()

    return vectorstore