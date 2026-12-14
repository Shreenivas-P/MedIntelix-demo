import json
from typing import Optional

from config import GROQ_API_KEY, GROQ_MODEL


class GroqUnavailableError(RuntimeError):
    pass


class GroqClient:
    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None):
        self.api_key = GROQ_API_KEY if api_key is None else api_key
        self.model = model or GROQ_MODEL

    def is_configured(self):
        return bool(self.api_key)

    def complete(self, prompt, temperature=0.2, max_tokens=1800):
        if not self.is_configured():
            raise GroqUnavailableError(
                "GROQ_API_KEY is not configured. Add it to .env or Streamlit secrets."
            )
        try:
            from groq import Groq

            client = Groq(api_key=self.api_key)
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a precise healthcare information assistant."},
                    {"role": "user", "content": prompt},
                ],
                temperature=temperature,
                max_completion_tokens=max_tokens,
            )
            return response.choices[0].message.content.strip()
        except GroqUnavailableError:
            raise
        except Exception as exc:
            message = str(exc)
            if "model_not_found" in message.lower():
                raise GroqUnavailableError(
                    f"The configured Groq model '{self.model}' is unavailable to this API key. "
                    "Choose an enabled model in GROQ_MODEL."
                ) from exc
            if "rate" in message.lower():
                raise GroqUnavailableError("Groq rate limit reached. Please wait and try again.") from exc
            raise GroqUnavailableError(f"Groq request failed: {message}") from exc

    def extract_json(self, prompt):
        response = self.complete(prompt, temperature=0.1, max_tokens=2200)
        cleaned = response.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.strip("`")
            if cleaned.lower().startswith("json"):
                cleaned = cleaned[4:].strip()
        try:
            parsed = json.loads(cleaned)
            return parsed if isinstance(parsed, list) else []
        except json.JSONDecodeError:
            return []
