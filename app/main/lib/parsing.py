import re
import json
from typing import Optional, Dict, Any

def extract_json(text: str) -> Optional[Dict[str, Any]]:
    """Extrait et analyse le JSON d'une chaîne de texte, retournant uniquement l'objet JSON"""

    json_output_dict: Optional[Dict[str, Any]] = None

    json_match: Optional[re.Match[str]] = re.search(r"```json\s*([\s\S]*?)\s*```", text)
    if json_match:
        json_string: str = json_match.group(1).strip()
        json_string = json_string.replace('\\"', '"')
        try:
            json_output_dict = json.loads(json_string)
        except json.JSONDecodeError as e:
            print(f"Erreur de décodage JSON: {e}")
            json_output_dict = None
    elif text.startswith("{") and text.endswith("}"):
        try:
            json_output_dict = json.loads(text)
        except json.JSONDecodeError as e:
            print(f"Erreur de décodage JSON {e}")
            json_output_dict = None

    return json_output_dict