from fastapi import FastAPI, UploadFile, File, Form
from typing import Optional
import torch
from PIL import Image
from transformers import AutoModelForCausalLM

app = FastAPI()

"""
Usage :
python -m uvicorn app_ovis:app --host 0.0.0.0 --port 8000
"""

# Charger le modèle
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = AutoModelForCausalLM.from_pretrained("AIDC-AI/Ovis2-8B",
                                             torch_dtype=torch.bfloat16,
                                             multimodal_max_length=32768,
                                             trust_remote_code=True,
                                             cache_dir=".cache"
                                            ).to(device)
text_tokenizer = model.get_text_tokenizer()
visual_tokenizer = model.get_visual_tokenizer()

@app.post("/api/ovis/predict")
async def predict(
    image: Optional[UploadFile] = File(None),
    prompt: str = Form(...)
):
    images = None

    # Traitement de l'image
    print("oui!")

    if image:
        try:
            img = Image.open(image.file)
            img = Image.open(image.file).convert("RGB")
            images = [img]
        except Exception as e:
            return {"error": f"Erreur lors du traitement de l'image : {str(e)}"}

    # Construction du prompt
    query = f'<image>\n{prompt}'

    # Préparation des entrées
    max_partition = 9
    prompt, input_ids, pixel_values = model.preprocess_inputs(query, images, max_partition=max_partition)
    attention_mask = torch.ne(input_ids, text_tokenizer.pad_token_id)
    input_ids = input_ids.unsqueeze(0).to(device=model.device)
    attention_mask = attention_mask.unsqueeze(0).to(device=model.device)
    if pixel_values is not None:
        pixel_values = pixel_values.to(dtype=visual_tokenizer.dtype, device=visual_tokenizer.device)
        pixel_values = [pixel_values]

    # Génération
    with torch.inference_mode():
        gen_kwargs = dict(
            max_new_tokens=1024,
            do_sample=False,
            top_p=None,
            top_k=None,
            temperature=None,
            repetition_penalty=None,
            eos_token_id=model.generation_config.eos_token_id,
            pad_token_id=text_tokenizer.pad_token_id,
            use_cache=True
        )

        output_ids = model.generate(
            input_ids,
            pixel_values=pixel_values,
            attention_mask=attention_mask,
            **gen_kwargs
        )[0]

        output = text_tokenizer.decode(output_ids, skip_special_tokens=True)
    return {"output": output}
