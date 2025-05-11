from lmdeploy import pipeline, TurbomindEngineConfig, ChatTemplateConfig
from lmdeploy.vl import load_image
from PIL import Image

print("Current CUDA device:", torch.cuda.current_device())
print("Device name:", torch.cuda.get_device_name(0))

model = 'OpenGVLab/InternVL3-8B'

image_path = '/home/signaletique/Documents/signaletique/test1/5.webp'
image = Image.open(image_path)

# question = '''<image>\nRécupère le texte en format json en extrayant les différentes configurations possibles en fonction 
# de la tension, de l'intensité, etc... Il peut y avoir une, deux ou plus de configurations. Chaque possibilité de branchement correspond à une configuration.
# Par exemple : 
# {
#     "manufacturer": "SIEMENS",
#     "model": "ELMO-G 2BH1640-7GH41",
#     "serial_number": "E N8 31 9485 01 001 /01",
#     "norm": ["EN 60034", "IEC 60034"],
#     "standard": "CE",
#     "type": "3~ Motor",
#     "ip_rating": 55,
#     "weight_kg": null,
#     "insulation_class": "F",
#     "ambient_temperature": null,
#     "configurations": [
#       {
#           "frequency": 50,
#           "V": 390,
#           "A": 14.7,
#           "wiring": "Y",
#           "power_kW": 5.5,
#           "rpm": 2880,
#           "cos_phi": null,
#           "efficiency": null
#       },
#       {
#           "frequency": 60,
#           "V": 420 ,
#           "A": 14.7,
#           "wiring": "Y",
#           "power_kW": 6.3,
#           "rpm": 3470,
#           "cos_phi": null,
#           "efficiency": null
#       }
#     ]
#   }'''


# pipe = pipeline(model, backend_config=TurbomindEngineConfig(session_len=16384, tp=1), chat_template_config=ChatTemplateConfig(model_name='internvl2_5'))
# response = pipe((question, image))
# print(response.text)




