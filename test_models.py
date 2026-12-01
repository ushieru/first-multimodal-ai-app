from google import genai
from google.genai.errors import APIError

client = genai.Client()

print("Buscando modelos disponibles en tu cuenta...\n")

for m in client.models.list():
    nombre = m.name.replace("models/", "")
    acciones = getattr(m, "supported_actions", []) or []
    
    if "gemini" in nombre and "generateContent" in acciones:
        try:
            res = client.models.generate_content(
                model=nombre,
                contents="Di 'OK' en una palabra."
            )
            print(f"✅ DISPONIBLE: {nombre} -> Respuesta: {res.text.strip()}")
        except APIError as e:
            print(f"❌ FALLÓ:      {nombre} -> Código {e.code}: {e.message[:80]}...")
        except Exception as e:
            print(f"⚠️ ERROR:      {nombre} -> {type(e).__name__}: {e}")