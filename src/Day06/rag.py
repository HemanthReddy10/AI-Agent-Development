import os

from dotenv import load_dotenv
from openai import OpenAI
from retriever import load_documents
from similarity import cosine_similarity
from test_embedding import create_embedding
from tool_manager import *

#Load configuration from the .env file
load_dotenv()

#Load documents
documents=load_documents()

document_embeddings={}

for filename,content in documents.items():
    document_embeddings[filename]=create_embedding(content)
    


#create a client that communicates with AI Model
client=OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("My AI Assistant")
print("="*40)

#Dynamic Input just like ChatGPT
while True:
    user_input=input("\nYou:")

    if user_input.lower()=="quit" or user_input.lower()=="exit":
        print("\nAI : Goodbye! Have a great day.")
        break
    
    
    question_embedding=create_embedding(user_input)
    
    best_score=-1
    best_document=None
    
    for filename,embedding in document_embeddings.items():
        score=cosine_similarity(question_embedding,embedding)
        
        if score>best_score:
            best_score=score
            best_document=filename
            
    
    context=documents[best_document]
    
    prompt=f""" Answer the question using only following information
    Context:{context}
    Question:{user_input}"""
    
    conversation=[
    {
        "role":"system",
        "content":"Answer only from the provided context"
    },
    {
        "role":"user",
        "content":prompt
    }
    ]

    #send a question to the AI model
    response=client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=conversation
    )

    #Display the response
    print("\nAI:",response.choices[0].message.content)
    
