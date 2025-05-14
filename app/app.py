from flask import Flask, request, jsonify, render_template
from main.models import LanguageModel, OpenAIModel, GeminiModel, LocalModel, OVIS_API_URL, INTERNVL_API_URL
from main.lib import allowed_file, encode_image
from typing import Optional, List, Dict, Any

app: Flask = Flask(__name__)

PROMPT_FILE: str = 'prompt.txt'

@app.route('/upload', methods=['POST'])
def upload_file():
    model_choice: Optional[str] = request.form.get('model')
    llm_model: Optional[LanguageModel] = None

    if model_choice == "openai":
        llm_model = OpenAIModel()
    elif model_choice == "gemini":
        llm_model = GeminiModel()
    elif model_choice == "ovis":
        llm_model = LocalModel(OVIS_API_URL)
    elif model_choice == "internvl":
        llm_model = LocalModel(INTERNVL_API_URL)
    else:
        return jsonify({'error': f'Modèle LLM non supporté: {model_choice}'}), 400

    if llm_model is None:
        return jsonify({'error': f'Le modèle LLM "{model_choice}" n\'est pas configuré.'}), 500

    if 'image' not in request.files:
        return jsonify({'error': 'Aucun fichier image'}), 400
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'Aucun fichier sélectionné'}), 400
    if file and allowed_file(file.filename):
        try:
            image_data: bytes = file.read()
            image_base64: str = encode_image(image_data)

            try:
                with open(PROMPT_FILE, 'r', encoding='utf-8') as f:
                    prompt: str = f.read()
            except FileNotFoundError:
                return jsonify({'error': 'Fichier de prompt non trouvé'}), 500

            json_output_dict: Optional[Dict[str, Any]] = llm_model.analyze_image(image_base64, prompt)

            ordered_data_list: List[Dict[str, Any]] = []
            if isinstance(json_output_dict, dict):
                ordered_keys: List[str] = [
                    "manufacturer",
                    "model",
                    "serial_number",
                    "norm",
                    "standard",
                    "type",
                    "ip_rating",
                    "weight_kg",
                    "insulation_class",
                    "ambient_temperature",
                    "configurations"
                ]
                for key in ordered_keys:
                    if key in json_output_dict:
                        ordered_data_list.append({"key": key, "value": json_output_dict[key]})

            return jsonify({'message': 'Image analysée!', 'analysis': None, 'json_output': ordered_data_list}), 200

        except Exception as e:
            return jsonify({'error': f'{str(e)}'}), 500
    else:
        return jsonify({'error': 'Type de fichier non autorisé'}), 400

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)