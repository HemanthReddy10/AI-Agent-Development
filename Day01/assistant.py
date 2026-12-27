from openai import OpenAI
from dotenv import load_dotenv
import os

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

#Dynamic Input just like ChatGPT
while True:
    user_input=input("\nYou:")

    if user_input.lower()=="quit":
        print("\nAI : Goodbye! Have a great day.")
        break




    #send a question to the AI model
    response=client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role":"user",
                "content":user_input
            }
        ]
    )

    #Display the response
    print(response.choices[0].message.content)
