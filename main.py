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