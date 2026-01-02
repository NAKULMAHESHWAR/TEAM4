import os
from dotenv import load_dotenv
from groq import Groq
from rag.policy_retriever import retrieve_context

# ✅ LOAD .env FILE
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise RuntimeError(
        "GROQ_API_KEY not found. Make sure it is set in the .env file."
    )

client = Groq(api_key=API_KEY)

def generate_response(goal: str, customer_profile: str, product: str) -> str:
    """
    High-quality advisory using Groq, grounded strictly in policy PDFs.
    """

    policies = retrieve_context(goal)

    policy_text = "\n\n".join(
        f"Policy Source: {p['policy_name']}\n{p['content'][:1500]}"
        for p in policies
    )

    prompt = f"""
You are a senior bank relationship advisory assistant.

STRICT RULES:
- Use ONLY the provided policy text.
- Do NOT invent products, rules, or guarantees.
- Give clear, human-friendly advice.
- Include reasoning and risk disclosure.

Customer Profile:
{customer_profile}

Suggested Product:
{product}

Relevant Policy Text:
{policy_text}

Now generate a professional, customer-ready financial advisory.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()
