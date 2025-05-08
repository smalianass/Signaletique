import requests
from typing import Optional, Dict, Any
import base64

class OvisModel:
    api_url: str

    def __init__(self, api_url: str = "http://localhost:8000/api/ovis/predict"):
        self.api_url = api_url

    def analyze_image(self, base64_image: str, prompt: str) -> Optional[Dict[str, Any]]:
        try:
            image_data: str = base64_image
            files: Dict[str, Any] = {
                "image": ("image.jpg", base64.b64decode(image_data), "image/jpeg")
            }
            data: Dict[str, str] = {
                "prompt": prompt
            }

            response: requests.Response = requests.post(self.api_url, files=files, data=data)

            if response.status_code == 200:
                return response.json()
            else:
                print(f"Erreur lors de la communication avec le service FastAPI : {response.status_code}")
                return None

        except Exception as e:
            print(f"Erreur dans l'analyse de l'image : {e}")
            return None