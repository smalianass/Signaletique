
import torch
from PIL import Image
from transformers import AutoModelForCausalLM

# load model
model = AutoModelForCausalLM.from_pretrained("AIDC-AI/Ovis2-4B",
                                             torch_dtype=torch.bfloat16,
                                             multimodal_max_length=32768,
                                             trust_remote_code=True).cuda()
text_tokenizer = model.get_text_tokenizer()
visual_tokenizer = model.get_visual_tokenizer()

# single-image input
# Chemin de l'image
image_path = '/home/signaletique/Documents/signaletique/tests/Nord test/7.webp'
image = Image.open(image_path)
images = [image]

max_partition = 9

# Texte d'instruction pour récupérer le texte dans un format JSON structuré
text = '''Récupère le texte en format json en extrayant les différentes configurations possibles en fonction 
de la tension, de l'intensité, etc... Il peut y avoir une, deux ou plus de configurations. Chaque possibilité de branchement correspond à une configuration.
Par exemple : 
{
    "manufacturer": "SIEMENS",
    "model": "ELMO-G 2BH1640-7GH41",
    "serial_number": "E N8 31 9485 01 001 /01",
    "norm": ["EN 60034", "IEC 60034"],
    "standard": "CE",
    "type": "3~ Motor",
    "ip_rating": 55,
    "weight_kg": null,
    "insulation_class": "F",
    "ambient_temperature": null,
    "configurations": [
      {
          "frequency": 50,
          "V": 390,
          "A": 14.7,
          "wiring": "Y",
          "power_kW": 5.5,
          "rpm": 2880,
          "cos_phi": null,
          "efficiency": null
      },
      {
          "frequency": 60,
          "V": 420 ,
          "A": 14.7,
          "wiring": "Y",
          "power_kW": 6.3,
          "rpm": 3470,
          "cos_phi": null,
          "efficiency": null
      }
    ]
  }'''
query = f'<image>\n{text}'


# format conversation
prompt, input_ids, pixel_values = model.preprocess_inputs(query, images, max_partition=max_partition)
attention_mask = torch.ne(input_ids, text_tokenizer.pad_token_id)
input_ids = input_ids.unsqueeze(0).to(device=model.device)
attention_mask = attention_mask.unsqueeze(0).to(device=model.device)
if pixel_values is not None:
    pixel_values = pixel_values.to(dtype=visual_tokenizer.dtype, device=visual_tokenizer.device)
pixel_values = [pixel_values]

# generate output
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
    output_ids = model.generate(input_ids, pixel_values=pixel_values, attention_mask=attention_mask, **gen_kwargs)[0]
    output = text_tokenizer.decode(output_ids, skip_special_tokens=True)
    print(f'Output:\n{output}')