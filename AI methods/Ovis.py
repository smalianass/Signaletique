from transformers import AutoModelForVision2Seq, AutoTokenizer
import torch
from PIL import Image

# Chargement du modèle et du tokenizer
model = AutoModelForVision2Seq.from_pretrained("OpenGVLab/InternVL3-9B")
tokenizer = AutoTokenizer.from_pretrained("OpenGVLab/InternVL3-9B")

# Chemin de l'image
image_path = '/home/signaletique/Documents/signaletique/test/test1/5.webp'
image = Image.open(image_path)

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

# Fusion de l'image et du texte dans une requête
query = f'<image>\n{text}'

# Prétraitement de l'image et du texte
inputs = tokenizer(images=image, text=query, return_tensors="pt")

# Exécution du modèle
with torch.no_grad():
    outputs = model.generate(**inputs)

# Affichage de la sortie
print(outputs)