import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_ticket(title: str, description: str):

    prompt = f"""
You are an IT support triage assistant.

Analyze the following ticket and return STRICT JSON in this format:

{{
  "category": "Network | Hardware | Software | Access | Security | Other",
  "severity": "Low | Medium | High | Critical",
  "priority_score": 1-5,
  "reason": "Short explanation of classification",
  "suggested_reply": "Professional response to the user",
  "troubleshooting_steps": ["Step 1", "Step 2", "Step 3"],
  "escalation_required": true or false
}}

Ticket Title: {title}
Ticket Description: {description}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert IT support triage assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {
            "error": "Model did not return valid JSON",
            "raw_output": content
        }
