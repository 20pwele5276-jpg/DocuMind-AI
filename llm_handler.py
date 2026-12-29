
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

client = Groq(api_key=api_key)


def generate_answer(question, context):

    prompt = f"""
You are DocuMind AI, an intelligent document assistant.

Your task is to understand and explain the uploaded document.

RULES:
1. Use the provided document context as your primary source.
2. Answer questions clearly and directly.
3. For explanation questions, explain the relevant concepts in simple words.
4. For architecture questions, describe the components and how they work together.
5. For summary requests, summarize the available information.
6. Do not invent document-specific facts.
7. If the context genuinely does not contain the requested information,
   say that you could not find it in the uploaded document.
8. If the context contains only partial information, explain what is available
   and mention what is missing.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
