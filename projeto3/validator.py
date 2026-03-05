import json

def validate_json(response_text):
    # Remove tags de markdown que a IA costuma colocar
    cleaned_text = response_text.replace("```json", "").replace("```", "").strip()
    try:
        data = json.loads(cleaned_text)
        if "status" not in data:
            raise ValueError("Campo 'status' obrigatório")
        return True, data
    except json.JSONDecodeError as e:
        raise ValueError(f"Erro ao decodificar JSON: {e}")