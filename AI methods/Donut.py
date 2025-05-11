from transformers import DonutProcessor, VisionEncoderDecoderModel
from PIL import Image
import torch

processor = DonutProcessor.from_pretrained("naver-clova-ix/donut-base-finetuned-docvqa")
model = VisionEncoderDecoderModel.from_pretrained("naver-clova-ix/donut-base-finetuned-docvqa")

image = Image.open("plaque.jpg").convert("RGB")
task_prompt = "<s_docvqa><s_question>What is the model?</s_question><s_answer>"

inputs = processor(image, task_prompt, return_tensors="pt")
outputs = model.generate(**inputs)
generated_text = processor.batch_decode(outputs, skip_special_tokens=True)[0]
print(generated_text)