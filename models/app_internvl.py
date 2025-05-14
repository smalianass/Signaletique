from fastapi import FastAPI, UploadFile, File, Form
from lmdeploy import pipeline, TurbomindEngineConfig, ChatTemplateConfig
from lmdeploy.vl import load_image
from PIL import Image
import torch
from typing import Optional

app = FastAPI()

"""
Usage :
python -m uvicorn app_internvl:app --host 0.0.0.0 --port 8000
"""

# Charger le modèle
model = 'OpenGVLab/InternVL3-2B'
text_tokenizer = model.get_text_tokenizer()
visual_tokenizer = model.get_visual_tokenizer()

@app.post("/api/ovis/predict")
async def predict(
    image: Optional[UploadFile] = File(None),
    prompt: str = Form(...)
):
    images = None

    # Traitement de l'image
    if image:
        try:
            img = Image.open(image.file)
            img = Image.open(image.file).convert("RGB")
            images = [img]
        except Exception as e:
            return {"error": f"Erreur lors du traitement de l'image : {str(e)}"}

    # Construction du prompt
    query = f'<image>\n{prompt}'

    pipe = pipeline(model, backend_config=TurbomindEngineConfig(session_len=16384, tp=1), chat_template_config=ChatTemplateConfig(model_name='internvl2_5'))
    output = pipe((query, image))
    return {"output": output}
