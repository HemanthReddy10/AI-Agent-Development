import os

from dotenv import load_dotenv
from openai import OpenAI
from tool_manager import *

#Load configuration from the .env file
load_dotenv()

client=OpenAI(
    base_url=os.getenv("VAAYA_BASE_URL"),
    api_key=os.getenv("VAAYA_API_KEY")
)

response=client.embeddings.create(
    model=os.getenv("VAAYA_EMBEDDING_MODEL"),
    input="Python is a programming language"
)

embedding=response.data[0].embedding
print(type(embedding))
print(len(embedding))

