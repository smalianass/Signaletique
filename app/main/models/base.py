from abc import ABC, abstractmethod
from typing import Optional, Dict, Any

class LanguageModel(ABC):
    @abstractmethod
    def analyze_image(self, base64_image: str, prompt: str) -> Optional[Dict[str, Any]]:
        """Analyse une image et renvoie un dictionnaire JSON contenant les résultats."""
        pass