# from fastapi import FastAPI


# app =FastAPI(title="RAGBOT")

# app.get("/test")
# async def test():
import fastapi
import uvicorn
import langchain
import chromadb
import sentence_transformers
import pypdf
import dotenv
import requests
import aiofiles
import loguru
import tiktoken
import tenacity
import streamlit

print("✅ All imports successful")
