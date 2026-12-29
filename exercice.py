from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
api_key=os.getenv("OPENROUTER_API_KEY")
client=OpenAI(api_key=api_key,base_url="https://openrouter.ai/api/v1")
#question=input("ask your question ")
messages = [
    {
        "role": "system",
        "content": "tu est un prof de programmation repont en francais p."
    },
    {
        "role": "user",
        "content": "qui a inventé le langage python"
    }
]
res=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)
print("\n AI Answer:")
print(res.choices[0].message.content)
#convesation history
messages=[
      
        {
        "role": "system",
        "content": "tu es un professeur de  JAVA. Répond en français simple. explique les concepts de programmation de manière claire et concise. Fournis des exemples de code lor<<<sque c'est pertinent. Aide l'utilisateur à comprendre les bases et les bonnes pratiques de la programmation en JAVA."
        }
                
    ]
messages.append(
    {
        "role": "user",
        "content": "what is OOP ?"
    })

res=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
 
)
answer=res.choices[0].message.content
print("\nAi:",answer)
#save the conversation history
messages.append(
    
    {
        "role": "assistant",
        "content": answer
    }
)


#second question
messages.append(
    {
        "role": "user",
        "content": "What programming language am i learning ?"
    }
)
res2=client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)
print("\nAi:",res2.choices[0].message.content)



