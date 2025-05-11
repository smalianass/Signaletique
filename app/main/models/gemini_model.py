import google.generativeai as genai
import os
import json
from main.models.base import LanguageModel
from dotenv import load_dotenv
from typing import Optional, Dict, Any
from main.lib import decode_image
from main.lib import extract_json

load_dotenv()
GEMINI_API_KEY: Optional[str] = os.environ.get("GEMINI_API_KEY")

class GeminiModel(LanguageModel):
    model: genai.GenerativeModel
    api_key: Optional[str]
    model_name: str

    def __init__(self, api_key: Optional[str] = GEMINI_API_KEY, model_name: str = "gemini-2.0-flash"):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name=model_name)
        self.api_key = api_key
        self.model_name = model_name

    def analyze_image(self, base64_image: str, prompt: str) -> Optional[Dict[str, Any]]:
        if not self.api_key:
            print("Clé API de Gemini manquante.")
            self.client = None
            return

        try:
            image_bytes = decode_image(base64_image)

            response = self.model.generate_content([
                {"text": prompt},
                {"inline_data": {"mime_type": "image/jpeg", "data": image_bytes}}
            ])

            if response and response.text:
                return extract_json(response.text)
            else:
                print("Réponse de Gemini vide.")
                return None

        except Exception as e:
            print(f"Erreur lors de l'appel à l'API Gemini pour l'analyse d'image : {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"Erreur lors du décodage de la réponse JSON de Gemini : {e}")
            return None
