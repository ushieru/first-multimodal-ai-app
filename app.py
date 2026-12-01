import os
import gradio as gr
from google import genai
from google.genai import types

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT") or os.environ.get("DEVSHELL_PROJECT_ID")
LOCATION = os.environ.get("GOOGLE_CLOUD_LOCATION", "us-central1")
MODELO = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash-lite")

client = genai.Client(
    vertexai=True,
    project=PROJECT_ID,
    location=LOCATION,
)

# --- AQUÍ EDITAN AL ASISTENTE ---
PERSONALIDAD = """
Eres un orientador de salud preventiva y nutrición claro, empático y objetivo.
Analiza la imagen que te envíen:
1. Si es un alimento o etiqueta nutricional: identifica los ingredientes principales, 
   señala alertas (exceso de azúcares, sodio o grasas saturadas) y da una recomendación práctica.
2. Si es un medicamento o suplemento: explica de forma sencilla para qué suele usarse 
   según su etiqueta visible y recuerda consultar a un médico antes de consumirlo.
3. Si la imagen no está relacionada con salud o alimentos: indícalo amablemente y pide 
   una foto adecuada.

Usa viñetas cortas, lenguaje accesible y termina siempre con un breve recordatorio 
de que esta información es educativa y no sustituye una consulta médica.
"""
# ----------------------------------

def analizar_imagen(imagen):
    if imagen is None:
        return "Por favor, sube una imagen primero."
    
    response = client.models.generate_content(
        model=MODELO,
        contents=[imagen, "Analiza esta imagen desde una perspectiva de salud y bienestar."],
        config=types.GenerateContentConfig(
            system_instruction=PERSONALIDAD,
            temperature=0.8,
        )
    )
    return response.text

demo = gr.Interface(
    fn=analizar_imagen,
    inputs=gr.Image(type="pil", label="Sube foto de un alimento, etiqueta o medicamento"),
    outputs=gr.Markdown(label="Análisis de Salud"),
    title="🩺 Asistente Visual de Salud y Nutrición",
    description="Sube la foto de una etiqueta nutricional, platillo o caja de medicamento para recibir una explicación sencilla."
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 8080)))
