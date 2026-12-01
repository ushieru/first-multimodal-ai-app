import os
from google import genai
from google.genai.errors import APIError

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT") or os.environ.get("DEVSHELL_PROJECT_ID")
LOCATION = os.environ.get("GOOGLE_CLOUD_LOCATION", "global")

MODELOS_A_PROBAR = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-3.1-flash-lite",
    "gemini-3.8-flash",
    "gemini-3-flash-preview",
    "gemini-3.1-pro-preview",
]

client = genai.Client(
    vertexai=True,
    project=PROJECT_ID,
    location=LOCATION,
)

print(f"Probando modelos de Vertex AI en proyecto '{PROJECT_ID}' (región: {LOCATION})...\n")

for nombre in MODELOS_A_PROBAR:
    try:
        res = client.models.generate_content(
            model=nombre,
            contents="Di 'OK' en una palabra.",
        )
        print(f"✅ DISPONIBLE: {nombre} -> Respuesta: {res.text.strip()}")
    except APIError as e:
        print(f"❌ FALLÓ:      {nombre} -> Código {e.code}: {str(e.message)[:80]}...")
    except Exception as e:
        print(f"⚠️ ERROR:      {nombre} -> {type(e).__name__}: {e}")