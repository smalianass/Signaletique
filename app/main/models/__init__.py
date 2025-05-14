from .base import LanguageModel
from .openai_model import OpenAIModel
from .gemini_model import GeminiModel
from .local_model import LocalModel

import os
from dotenv import load_dotenv

load_dotenv()
OVIS_API_URL = os.environ.get("OVIS_API_URL")
INTERNVL_API_URL = os.environ.get("INTERNVL_API_URL")

__all__ = ["LanguageModel", "OpenAIModel", "GeminiModel", "LocalModel"]
