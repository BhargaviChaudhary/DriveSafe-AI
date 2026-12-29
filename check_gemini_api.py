
import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found!")
    raise SystemExit(1)

model = "gemini-3.5-flash-lite"

url = (
    f"https://generativelanguage.googleapis.com/v1beta/"
    f"models/{model}:generateContent"
)

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": api_key
}

data = {
    "contents": [
        {
            "parts": [
                {
                    "text": "Hello Gemini! Explain motor insurance "
                            "in three simple sentences."
                }
            ]
        }
    ]
}

print("Sending request to Gemini...")

try:
    response = requests.post(
        url,
        headers=headers,
        json=data,
        timeout=60
    )

    print("HTTP Status:", response.status_code)

    if response.status_code == 200:
        result = response.json()

        answer = result["candidates"][0]["content"]["parts"][0]["text"]

        print("\nGemini says:")
        print(answer)

        print("\nSUCCESS! Our first AI response works!")

    else:
        print("API Error:")
        print(response.text[:1500])

except requests.exceptions.RequestException as error:
    print("Connection error:", error)

