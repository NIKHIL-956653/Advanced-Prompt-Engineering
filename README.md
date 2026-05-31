# Advanced Prompt Engineering
### 6 Core Prompting Techniques with Live Examples

Demonstrates production-grade prompt engineering techniques used to
improve LLM output quality — from zero-shot to dynamic context injection.

## Techniques Covered

| # | Technique | What It Does |
|---|-----------|--------------|
| 1 | Zero-shot | Direct ask, no examples |
| 2 | Few-shot | Examples teach the pattern |
| 3 | Chain of Thought | Step-by-step reasoning |
| 4 | Role prompting | Expert persona for better answers |
| 5 | Dynamic prompts | Inject real data (Jira, history, context) |
| 6 | Structured output | Force clean JSON responses |

## Key Insight — Bad vs Good Prompts
❌ BAD:  "write about login"
✅ GOOD: "You are a senior technical writer.
Write a structured document for a JWT login
system with Overview, Requirements,
Implementation, Security sections."

The same LLM produces dramatically better output with
well-engineered prompts!

## Tech Stack

- Python
- OpenRouter (Gemini 2.0 Flash)
- python-dotenv

## Setup

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create `.env`:
OPENROUTER_API_KEY=your_key

## Run

```bash
python prompt_techniques.py
```

## Dynamic Prompting (Real Production Use)

This is the technique used in production document assistants —
inject Jira tickets, product history, and user context into
prompt templates dynamically:

```python
dynamic_prompt(
    jira_ticket="DEMO-1: Build authentication",
    product_history="Previously used session auth",
    user_context="Team prefers FastAPI + MongoDB"
)
```

The LLM tailors output to the exact context provided!

## Interview Answer

"Prompt engineering is structuring LLM inputs to maximize output
quality without retraining. I use six core techniques: zero-shot
for simple tasks, few-shot to demonstrate patterns, chain-of-thought
for complex reasoning, role prompting to set expert personas,
dynamic prompts to inject real-time context like Jira tickets and
product history, and structured output to force clean JSON. In
production, dynamic prompting improved our documentation quality
significantly by tailoring each prompt to ticket data and user context."

## Author

**Nikhil Chandra Sairam Tokala**
AI/ML Engineer | GenAI Engineer | DevOps
Dubai, UAE
[LinkedIn](https://linkedin.com/in/nikhil-chandra-133ncsr200233) |
[GitHub](https://github.com/NIKHIL-956653)