import os
from openai import OpenAI
from groq import Groq
from google import genai

class LLMClient:
    def __init__(self, provider="openai"):
        self.provider = provider
        if provider == "openai":
            self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            self.model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
        elif provider == "groq":
            self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))
            self.model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
        elif provider == "gemini":
            self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
            self.model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    def generate_text(self, system_prompt, user_prompt, temperature=0.2):
        if self.provider in ["openai", "groq"]:
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
            response = self.client.chat.completions.create(
                model=self.model, messages=messages, temperature=temperature
            )
            return response.choices[0].message.content.strip()
        elif self.provider == "gemini":
            full_prompt = f"{system_prompt}\n\nUsuário: {user_prompt}"
            response = self.client.models.generate_content(model=self.model, contents=full_prompt)
            return response.text.strip()