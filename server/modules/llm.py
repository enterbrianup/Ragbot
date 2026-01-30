import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA

# Load environment variables (like your API keys) from the .env file
load_dotenv()

GROQ_API_KEY = os.environ.get('GROQ_API_KEY')

def get_llm_chain(vectorstore):
    # Initialize the Llama 3 model using Groq for high-speed inference
    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model_name="llama3-70b-8192"
    )

    # Turn the vector database into a search engine (retriever)
    # We configure it to find the top 3 most relevant chunks of text for every question
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    # Build the final Q&A chain that connects the LLM to your data
    # chain_type="stuff" simply "stuffs" the retrieved context into the prompt
    return RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True # We want to see which document chunks were used for the answer
    )
