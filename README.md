# 🩺 Tu Primera App de IA Multimodal: Asistente Visual de Salud y Nutrición

¡Bienvenido/a! En este proyecto vas a crear y personalizar tu propia aplicación web con **Inteligencia Artificial capaz de ver y analizar imágenes** (IA Multimodal), usando **Google Gemini en Vertex AI (Google Cloud)** y **Gradio**.

> 💡 **¿No sabes programar?** ¡No te preocupes! No necesitas instalar nada en tu computadora ni tener experiencia previa. Sigue estos pasos uno por uno y en pocos minutos tendrás tu app funcionando usando tu proyecto y créditos de **Google Cloud** (sin necesidad de crear llaves en AI Studio).

---

## 📦 ¿Qué hay en este proyecto?

Por defecto, la aplicación funciona como un **Asistente Visual de Salud y Nutrición**: subes la foto de un platillo, una etiqueta nutricional o la caja de un medicamento, y la IA te explica qué contiene en lenguaje sencillo. ¡Pero tú podrás cambiarle la personalidad para que analice lo que quieras!

El proyecto contiene 3 archivos principales:
* 📄 **`app.py`**: Es el corazón de la aplicación. Crea la página web donde subes las fotos, se conecta a Gemini a través de **Vertex AI** y contiene las instrucciones (`PERSONALIDAD`) que le dicen a la Inteligencia Artificial cómo debe responder.
* 📋 **`requirements.txt`**: Una pequeña lista con las herramientas necesarias para que la app funcione (`google-genai` para conectarse a Gemini en Vertex AI, `gradio` para crear la página web y `pillow` para procesar imágenes).
* 🔍 **`test_models.py`**: Una herramienta opcional de diagnóstico por si quieres verificar qué modelos de Gemini están activos en tu proyecto de Google Cloud.

---

## 🚀 Guía paso a paso para ponerlo en marcha

### Paso 1: Abre el proyecto en la nube (Google Cloud Shell)
En lugar de instalar programas en tu computadora, usaremos una computadora virtual gratuita en tu navegador.

1. Haz clic en el siguiente botón para abrir el proyecto directamente en **Google Cloud Shell** (inicia sesión con la cuenta de Google que tiene tus créditos de Google Cloud):

   [![Open in Cloud Shell](https://gstatic.com/cloudssh/images/open-btn.svg)](https://shell.cloud.google.com/cloudshell/editor?cloudshell_git_repo=https://github.com/ushieru/first-multimodal-ai-app)
2. Si te pregunta si confías en el repositorio, haz clic en **"Confirmar"** o **"Trust repo"**.
3. Verás la pantalla dividida en dos: arriba un **editor de archivos** (como un bloc de notas) y abajo una **terminal** (una pantalla con letras donde escribiremos comandos).

---

### Paso 2: Conecta tu proyecto de Google Cloud y activa Vertex AI
En lugar de usar una llave externa (API Key), tu aplicación se conectará directamente a **Vertex AI** usando tu proyecto de Google Cloud y tus créditos.

1. En la **terminal** (la ventana de abajo), revisa qué proyecto tienes activo o lista tus proyectos disponibles:

```bash
gcloud projects list
```

2. Selecciona el proyecto donde tienes tus créditos reemplazando `TU_ID_DE_PROYECTO` por el `PROJECT_ID` que apareció en la lista:

```bash
gcloud config set project TU_ID_DE_PROYECTO
```

3. Guarda tu proyecto y región en variables de entorno y habilita la API de **Vertex AI**:

```bash
export GOOGLE_CLOUD_PROJECT=$(gcloud config get-value project)
export GOOGLE_CLOUD_LOCATION="us-central1"
gcloud services enable aiplatform.googleapis.com
```

*(Si te aparece una ventana pidiendo autorizar a Cloud Shell, haz clic en **"Autorizar"**).*

> 💡 **Tip:** En Cloud Shell las credenciales funcionan automáticamente. Si corres este proyecto en tu propia computadora (o si alguna vez te aparece un error de autenticación), ejecuta `gcloud auth application-default login`.

---

### Paso 3: Instala las herramientas y dale personalidad a tu IA

1. Primero, instalemos las herramientas que necesita la app. Copia y pega este comando en la **terminal** y presiona **Enter**:

```bash
pip install -r requirements.txt
```
*(Espera unos segundos a que terminen de descargarse).*

2. Ahora viene la parte divertida: **personalizar tu IA**.
   * En el panel de archivos (a la izquierda), haz clic en el archivo **`app.py`** para abrirlo.
   * Busca la sección que dice `# --- AQUÍ EDITAN AL ASISTENTE ---` (alrededor de la línea 16).
   * Verás un texto dentro de `PERSONALIDAD = """ ... """`. Por defecto es un orientador de salud y nutrición, pero **puedes borrar ese texto y escribir lo que tú quieras** en español normal.
   * *Ejemplos de ideas:*
     * 🐶 *"Eres un veterinario experto en perros que identifica razas y el estado de ánimo de la mascota en la foto..."*
     * 👗 *"Eres un crítico de moda divertido que da consejos para combinar la ropa de la foto..."*
     * 🌱 *"Eres un experto en plantas que identifica qué planta es y cómo cuidarla..."*
   * *(Opcional)* Si también quieres cambiar el título de la página web, puedes editar los textos de `title` y `description` que están casi al final del archivo (líneas 50 y 51).

---

### Paso 4: ¡Enciende y prueba tu aplicación!

1. En la **terminal** de abajo, escribe este comando y presiona **Enter**:

```bash
python app.py
```

2. Cuando veas un mensaje que dice `Running on local URL: http://0.0.0.0:8080`, tu aplicación ya está encendida.
3. Para verla en pantalla:
   * Busca el botón de **Vista previa web** (Web Preview) en la barra superior derecha de Cloud Shell (tiene el ícono de un ojo o una pequeña pantalla con una lupa).
   * Haz clic en **"Vista previa en el puerto 8080"** (Preview on port 8080).
4. ¡Se abrirá una nueva pestaña con tu aplicación! Sube una foto desde tu computadora o celular, haz clic en **"Submit"** y observa cómo responde tu IA.

> 💡 **Tip:** Si quieres volver a cambiar la personalidad de tu IA mientras está encendida, presiona las teclas `Ctrl + C` en la terminal para apagarla, edita `app.py` y vuelve a ejecutar `python app.py`.
>
> 🔍 **Diagnóstico:** Si tienes algún problema al conectar con Gemini, ejecuta `python test_models.py` en la terminal para verificar qué modelos de Vertex AI están disponibles en tu proyecto y región.

---

### Paso 5 (Opcional): Publica tu app en Internet con Google Cloud Run 🌐
*(Este paso te permite llevar tu app a un enlace público para compartirlo con cualquier persona, usando tus mismos créditos de Google Cloud y sin exponer llaves API).*

1. Si tu app sigue encendida en la terminal, deténla presionando `Ctrl + C`.
2. Dale permiso al servicio de **Cloud Run** para usar **Vertex AI** en tu proyecto:

```bash
PROJECT_NUMBER=$(gcloud projects describe $GOOGLE_CLOUD_PROJECT --format="value(projectNumber)")
gcloud projects add-iam-policy-binding $GOOGLE_CLOUD_PROJECT \
  --member="serviceAccount:${PROJECT_NUMBER}-compute@developer.gserviceaccount.com" \
  --role="roles/aiplatform.user"
```

3. Ejecuta el siguiente comando en la terminal para desplegar tu app en **Cloud Run**:

```bash
gcloud run deploy mi-app-multimodal \
  --source . \
  --region $GOOGLE_CLOUD_LOCATION \
  --port 8080 \
  --allow-unauthenticated \
  --set-env-vars GOOGLE_CLOUD_PROJECT=$GOOGLE_CLOUD_PROJECT,GOOGLE_CLOUD_LOCATION=$GOOGLE_CLOUD_LOCATION
```

4. Si te pregunta si deseas habilitar servicios (como Cloud Run o Cloud Build), presiona **Enter** o escribe `y` para aceptar.
5. Al terminar, te dará una dirección web (`Service URL`) que podrás abrir desde cualquier celular o compartir con tus amigos.
