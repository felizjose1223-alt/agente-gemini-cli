import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")

try:
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Responde solamente: Conexion exitosa con Gemini."
    )

    print(response.text)

except Exception as e:
    print("ERROR:", e)
