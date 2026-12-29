import os

from dotenv import load_dotenv
from openai import OpenAI

#Load configuration from the .env file
load_dotenv()

#create a client that communicates with AI Model-OLLAMA
client=OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("My AI Assistant")
print("="*40)

#Storing Context
#Added system prompt for assigning a role to our assistant
conversation=[
    {
        "role":"system",
        "content":"You are a friendly AI teacher.Explain every concept in simple language along with real-life examples."
    }
]

#Dynamic Input just like ChatGPT
while True:
    user_input=input("\nYou:")
    #adding user messages to the conversation
    conversation.append(
        {
            "role":"user",
            "content":user_input
        }
    )

    if user_input.lower()=="quit" or user_input.lower()=="exit":
        print("\nAI : Goodbye! Have a great day.")
        break

    #send a question to the AI model
    response=client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=conversation
    )

    #Display the response
    print(response.choices[0].message.content)
    
    #adding assistant messages to the conversation
    conversation.append(
        {
            "role":"assistant",
            "content":response.choices[0].message.content
        }
    )
