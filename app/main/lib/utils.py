import base64
from typing import Set

ALLOWED_EXTENSIONS: Set[str] = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename: str) -> bool:
    """Vérifie si l'extension du fichier est autorisée."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def encode_image(image_data: bytes) -> str:
    """Encode une image en base 64."""
    return base64.b64encode(image_data).decode('utf-8')

def decode_image(image_data: str) -> bytes:
    """Decode une image en base 64."""
    return base64.b64decode(image_data)