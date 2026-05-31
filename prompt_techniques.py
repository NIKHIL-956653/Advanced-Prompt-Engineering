"""
Advanced Prompt Engineering — 6 Techniques Demo
Demonstrates zero-shot, few-shot, chain-of-thought,
role prompting, dynamic prompts, and structured output.
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = "google/gemini-2.0-flash-lite-001"


def call_llm(messages):
    """Send messages to LLM and return response"""
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        json={"model": MODEL, "messages": messages}
    )
    return response.json()["choices"][0]["message"]["content"]


# ───── TECHNIQUE 1: ZERO-SHOT ─────
def zero_shot(task):
    """Just ask directly, no examples"""
    messages = [{"role": "user", "content": task}]
    return call_llm(messages)


# ───── TECHNIQUE 2: FEW-SHOT ─────
def few_shot(task):
    """Give examples first so LLM learns the pattern"""
    messages = [{
        "role": "user",
        "content": f"""Classify the sentiment as POSITIVE or NEGATIVE.

Example 1:
Text: "This product is amazing!"
Sentiment: POSITIVE

Example 2:
Text: "Worst purchase ever."
Sentiment: NEGATIVE

Now classify:
Text: "{task}"
Sentiment:"""
    }]
    return call_llm(messages)


# ───── TECHNIQUE 3: CHAIN OF THOUGHT ─────
def chain_of_thought(task):
    """Ask LLM to reason step by step"""
    messages = [{
        "role": "user",
        "content": f"{task}\n\nThink step by step before giving the final answer."
    }]
    return call_llm(messages)


# ───── TECHNIQUE 4: ROLE PROMPTING ─────
def role_prompt(task):
    """Give LLM a specific expert persona"""
    messages = [
        {
            "role": "system",
            "content": "You are a senior AWS solutions architect with 15 years of experience. Give precise, production-grade advice."
        },
        {"role": "user", "content": task}
    ]
    return call_llm(messages)


# ───── TECHNIQUE 5: DYNAMIC PROMPT ─────
def dynamic_prompt(jira_ticket, product_history, user_context):
    """Inject real data into prompt template (like our A1 project!)"""
    messages = [
        {
            "role": "system",
            "content": "You are a senior technical writer."
        },
        {
            "role": "user",
            "content": f"""Generate technical documentation.

JIRA TICKET:
{jira_ticket}

PRODUCT HISTORY:
{product_history}

USER CONTEXT:
{user_context}

Write a structured document tailored to the above context."""
        }
    ]
    return call_llm(messages)


# ───── TECHNIQUE 6: STRUCTURED OUTPUT ─────
def structured_output(task):
    """Force LLM to return clean JSON"""
    messages = [{
        "role": "user",
        "content": f"""Extract key information from this text.

Text: "{task}"

Return ONLY valid JSON in this format:
{{"topic": "...", "priority": "high/medium/low", "action_items": ["...", "..."]}}

No other text, just JSON."""
    }]
    return call_llm(messages)


# ───── COMPARISON: BAD vs GOOD PROMPT ─────
def compare_prompts():
    """Show difference between weak and strong prompts"""
    print("\n" + "="*60)
    print("BAD PROMPT vs GOOD PROMPT COMPARISON")
    print("="*60)

    bad = "write about login"
    print(f"\n❌ BAD PROMPT: '{bad}'")
    print("-"*40)
    print(call_llm([{"role": "user", "content": bad}])[:300])

    good = """You are a senior technical writer.
Write a structured technical document for a JWT-based login system.
Include sections: Overview, Technical Requirements, Implementation Steps, Security Considerations.
Keep it concise and production-focused."""
    print(f"\n✅ GOOD PROMPT: (detailed with role + structure)")
    print("-"*40)
    print(call_llm([{"role": "user", "content": good}])[:300])


if __name__ == "__main__":
    print("="*60)
    print("ADVANCED PROMPT ENGINEERING — 6 TECHNIQUES")
    print("="*60)

    print("\n1️⃣ ZERO-SHOT:")
    print(zero_shot("What is JWT authentication in one sentence?"))

    print("\n2️⃣ FEW-SHOT:")
    print(few_shot("The delivery was late and the food was cold."))

    print("\n3️⃣ CHAIN OF THOUGHT:")
    print(chain_of_thought("If a server handles 100 requests/sec and we have 5 servers, how many requests in 1 minute?"))

    print("\n4️⃣ ROLE PROMPTING:")
    print(role_prompt("How should I structure a scalable RAG pipeline?")[:400])

    print("\n5️⃣ DYNAMIC PROMPT:")
    print(dynamic_prompt(
        jira_ticket="DEMO-1: Build user authentication",
        product_history="Previously used session-based auth",
        user_context="Team prefers FastAPI + MongoDB"
    )[:400])

    print("\n6️⃣ STRUCTURED OUTPUT:")
    print(structured_output("We urgently need to fix the payment gateway bug and notify all customers."))

    compare_prompts()