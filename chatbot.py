import gradio as gr
import numpy as np
import requests
import faiss
from sentence_transformers import SentenceTransformer
#Load document
from pypdf import PdfReader

# with open("data/airline_policy_rag_practice.pdf","r",encoding="utf-8") as file:
    

    # print("Document loaded successfully")
    #Chunking

reader=PdfReader("data/airline_policy_rag_practice.pdf")
text="\n".join(page.extract_text() for page in reader.pages)
print("Document loaded successfully")
chunks=[text[i:i+100] for i in range(0,len(text),100)]
print(f"Total Length of chunks created:{len(chunks)}")
#Embeddings
embedding_model=SentenceTransformer("all-MiniLM-L6-v2")
# print("Embeddings shape:",embeddings.shape)
#  Convert chunking into embeddings
embeddings=embedding_model.encode(chunks)
# Store embeddings

index=faiss.IndexFlatIP(embeddings.shape[1])
index.add(np.array(embeddings,dtype="float32"))
# RAG CHATBOT FUNCTION

def chatbot(message, history):
    thanks_words=["thanks","thank","thank you so much","thank you"]
    if any(word in message.lower() for word in thanks_words) and len(message.split())<=6:
        return "you're welcome!Is there anything else I can help you with?"

    # Convert query into embedding

    query_embedding=embedding_model.encode([message])
    query_embedding=np.array(query_embedding,dtype="float32")

    # Retrive relevant chunk

    distance,indices=index.search(query_embedding,k=3)
    print("\nRetrived information:")
    retrieved_chunks=[]
    for i in indices[0]:
     print(chunks[i])
    retrieved_chunks.append(chunks[i])
    # Prepare context
    from multiprocessing import context
    # from zoneinfo import available_timezones


    content="\n".join(chunks)
    prompt=f"""
    You are an airline customer support assistant.
    Answer the question using ONLY provided contex.
    If not available in tne context,
    If  the customer says greetings like("hi","hello") or expresses thanks like("thank you"."thank you so much"),reply warmly with:"you're welcome!Is there anything else I can help you with?"
    say:"Sorry, this information is not available in the airline policy document."
    Context:{context}
    Customer question:
    {message}
    Answer:
    """
    # Send query to Ollama LLM
    response=requests.post("http://localhost:11434/api/generate",
    json={"model":"llama3.2",
    "prompt":prompt,
    "stream":False},
    timeout=120)
    response.raise_for_status()
    result=response.json()
    return result["response"]
# Create CHATGPT-like interface
demo=gr.ChatInterface(fn=chatbot,
title="Airline Customer AI Agent",
description="query")
# Launch chatbot
demo.launch(share=True)