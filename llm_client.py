from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY") 
client = genai.Client(api_key=api_key)

def gerar_resposta(prompt, temperature=0.1, response_mime_type=None):
    
    config = types.GenerateContentConfig(
        temperature=temperature,
        response_mime_type=response_mime_type
    )

    response = client.models.generate_content(
        model="gemini-3-flash-preview", 
        contents=prompt,
        config=config
    )
    return response.text