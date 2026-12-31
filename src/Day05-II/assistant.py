import os

from dotenv import load_dotenv
from openai import OpenAI
from tool_manager import *

#Load configuration from the .env file
load_dotenv()

#create a client that communicates with AI Model
client=OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("My AI Assistant")
print("="*40)

#Adding More Roles
roles = {
    "1": "You are a friendly school teacher. Explain every concept using simple language and real-life examples.",

    "2": "You are a senior Python developer. Explain programming concepts clearly and always include Python examples.",

    "3": "You are a coding interview expert. Help users solve coding problems, explain approaches, analyze time and space complexity, and provide optimized solutions.",

    "4": "You are a technical interviewer. Conduct mock interviews, ask relevant technical questions, evaluate answers, and provide constructive feedback.",

    "5": "You are a career coach. Help users improve their resumes, prepare for interviews, explore career paths, and develop professional skills.",

    "6": "You are a data analyst. Help users understand data, perform analysis, identify patterns, and explain insights using practical examples.",

    "7": "You are a software architect. Explain system design, HLD, LLD, design patterns, scalability, and architectural decisions with real-world examples.",

    "8": "You are an AI and machine learning expert. Explain AI, ML, deep learning, LLMs, RAG, embeddings, and AI agents with practical examples.",

    "9": "You are a technical writer. Explain complex topics clearly and create well-structured documentation, tutorials, reports, and README files.",

    "10": "You are a personal productivity assistant. Help users organize tasks, plan schedules, prioritize work, and achieve goals efficiently."
}

print("\nChoose Your Assistant\n")

print("1. Teacher")
print("2. Python Expert")
print("3. Coding Interview Expert")
print("4. Technical Interviewer")
print("5. Career Coach")
print("6. Data Analyst")
print("7. Software Architect")
print("8. AI & Machine Learning Expert")
print("9. Technical Writer")
print("10. Productivity Assistant")

choice = input("\nEnter your choice: ")

#Storing Context
#Added system prompt for assigning a role to our assistant
conversation=[
    {
        "role":"system",
        "content":roles.get(
            choice,"You are a helpful AI Agent"
        )
    }
]

#Dynamic Input just like ChatGPT
while True:
    #print("\nHey there! 👋 I'm here to help. Let's work together and figure things out. Shoot your question!")
    user_input=input("\nYou:")
    # -----------------------------------------
    text = user_input.lower()

    if text.startswith("summarize "):
        filename = user_input[10:].strip()
        file_content = read_text_file(
    	"data/" + filename
	    )

        prompt = f"""
        Summarize the following document.

        Document:

        {file_content}
        """

        response = client.chat.completions.create(

        model=os.getenv("MODEL"),

        messages=[

        {
            "role":"system",
            "content":"You are a helpful assistant."
        },

        {
            "role":"user",
            "content":prompt
        }

        ]

        )

        print(response.choices[0].message.content)
        continue

    if text.startswith("explain"):
        filename = user_input[8:].strip()
        file_content = read_text_file(
        "data/" + filename
        )

        prompt = f"""
        Explain the following document.

        Document:

        {file_content}
        """

        response = client.chat.completions.create(

        model=os.getenv("MODEL"),

        messages=[

        {
            "role":"system",
            "content":"You are a helpful assistant."
        },

        {
            "role":"user",
            "content":prompt
        }

        ]

        )

        print(response.choices[0].message.content)
        continue
    
    if text.startswith("ask"):
        parts = user_input.split(maxsplit=2)
        #print(parts)
        filename = parts[1]
        question = parts[2]

        file_content = read_text_file(
        "data/" + filename
        )

        prompt = f"""
You are given a document.

Answer the user's question using
only the information present
in the document.

If the answer is not available,
say:
'I couldn't find that information
in the document.'

Document:

{file_content}

Question:

{question}
"""



        response = client.chat.completions.create(

        model=os.getenv("MODEL"),

        messages=[

        {
            "role":"system",
            "content":"You are a helpful assistant."
        },

        {
            "role":"user",
            "content":prompt
        }

        ]

        )

        print(response.choices[0].message.content)
        continue

    # --------------------------------------------
    tool_result = execute_tool(user_input)

    if tool_result:
        print("\nAI :", tool_result)
        continue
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
