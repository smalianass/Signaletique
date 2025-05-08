import openai
from main.models.base import LanguageModel
import os
import json
from dotenv import load_dotenv
from typing import Optional, Dict, Any
from main.lib import extract_json

load_dotenv()
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

class OpenAIModel(LanguageModel):
    client: openai
    api_key: Optional[str]
    model_name: str

    def __init__(self, api_key: Optional[str] = OPENAI_API_KEY, model_name: str = "gpt-4.1-mini"):
        self.client = openai
        self.api_key = api_key
        self.model_name = model_name

    def analyze_image(self, base64_image: str, prompt: str) -> Optional[Dict[str, Any]]:
        if not self.api_key:
            print("Clé API d'OpenAI manquante.")
            return None

        try:
            image_url: str = f"data:image/jpeg;base64,{base64_image}"
            response: openai.ChatCompletion = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {"type": "image_url", "image_url": {"url": image_url, "detail": "low"}},
                        ],
                    }
                ],
                max_tokens=500
            )
            content: str = response.choices[0].message.content
            return extract_json(content)

        except Exception as e:
            print(f"Erreur lors de l'appel à l'API OpenAI pour l'analyse d'image: {e}")
            return None

        except json.JSONDecodeError as e:
            print(f"Erreur lors du décodage de la réponse JSON de Gemini : {e}")
            return None