
import requests
import json
import time

from config import GEMINI_API_KEY, GEMINI_URL


def generate_answer(question, retrieved_documents, conversation_history=None):

    if conversation_history is None:
        conversation_history = []

    policy_context = ""

    for document in retrieved_documents:
        policy_context += (
            f"\nPolicy: {document['policy']}\n"
            f"Page: {document['page']}\n"
            f"Content:\n{document['text']}\n"
        )

    history_text = ""

    for message in conversation_history:
        history_text += (
            f"\n{message['role']}: {message['content']}"
        )

    prompt = f"""
You are DriveSafe AI, a helpful motor insurance assistant.

Answer using ONLY the policy information below.

STRICT RULES:
1. Never invent or assume policy information.
2. If information is unavailable, clearly say so.
3. Use simple, customer-friendly language.
4. Include exact supporting quotations from the policy.
5. If no supporting information exists, use an empty source_quote.
6. Set is_supported to true only when directly supported.
7. When a question involves multiple deductible amounts,
   calculate and explain their combined total.
8. For a 2200cc car, the compulsory deductible is ₹2,000.
9. If the voluntary deductible of ₹2,500 is selected,
   explain that it is additional to the compulsory deductible.
10. Return valid JSON only.

RESPONSE FORMAT:
{{
  "reply": "Customer-friendly answer",
  "source_quote": "Exact policy quotation",
  "is_supported": true
}}

PREVIOUS CONVERSATION:
{history_text}

POLICY INFORMATION:
{policy_context}

CUSTOMER QUESTION:
{question}
"""

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.1,
            "responseMimeType": "application/json"
        }
    }

    # Retry temporary Gemini server errors
    for attempt in range(3):

        response = requests.post(
            GEMINI_URL,
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": GEMINI_API_KEY
            },
            json=payload,
            timeout=60
        )

        if response.status_code in [429, 500, 502, 503, 504]:

            if attempt < 2:
                wait_time = 2 ** (attempt + 1)
                print(
                    f"Gemini temporarily unavailable. "
                    f"Retrying in {wait_time} seconds..."
                )
                time.sleep(wait_time)
                continue

        response.raise_for_status()

        result = response.json()

        answer_text = (
            result["candidates"][0]["content"]["parts"][0]["text"]
        )

        answer = json.loads(answer_text)

        return answer

    raise RuntimeError("Gemini is temporarily unavailable. Please try again later.")
