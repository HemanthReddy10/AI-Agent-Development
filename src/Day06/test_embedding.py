import os

from dotenv import load_dotenv
from openai import OpenAI
from tool_manager import *
from similarity import cosine_similarity

#Load configuration from the .env file
load_dotenv()

client=OpenAI(
    base_url=os.getenv("VAAYA_BASE_URL"),
    api_key=os.getenv("VAAYA_API_KEY")
)

# Creating Reusable Embedding function instead of rewriting the code 

def create_embedding(content):
    embedding=client.embeddings.create(
    model=os.getenv("VAAYA_EMBEDDING_MODEL"),
    input=content
    ).data[0].embedding
    
    return embedding

# -----------------------------------------------------
# response=client.embeddings.create(
#     model=os.getenv("VAAYA_EMBEDDING_MODEL"),
#     input="Python is a programming language"
# )

# embedding=response.data[0].embedding
# print(type(embedding))
# print(len(embedding))

# # ------------------------------------------------------

# s1="Python is a programming language"
# s2="Python is a coding language which is very easy to get started"
# s3="I love Pizza"

# embedding1=client.embeddings.create(
#     model=os.getenv("VAAYA_EMBEDDING_MODEL"),
#     input=s1
# ).data[0].embedding
# embedding2=client.embeddings.create(
#     model=os.getenv("VAAYA_EMBEDDING_MODEL"),
#     input=s2
# ).data[0].embedding

# score=cosine_similarity(embedding1,embedding2)

# print(score)


# --------------------------------------------------------------------------




    
    
    
    

