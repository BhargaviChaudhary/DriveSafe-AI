
import requests
from config import GEMINI_API_KEY, GEMINI_URL

payload = {
    "contents": [
        {
            "parts": [
                {"text": "Reply with exactly: Gemini is working"}
            ]
        }
    ]
}

try:
    response = requests.post(
        GEMINI_URL,
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": GEMINI_API_KEY
        },
        json=payload,
        timeout=30
    )

    print("HTTP Status:", response.status_code)

    if response.status_code == 200:
        result = response.json()
        print("Gemini reply:")
        print(result["candidates"][0]["content"]["parts"][0]["text"])
    else:
        print("API error:")
        print(response.text[:1500])

except Exception as error:
    print("Connection error:", error)
