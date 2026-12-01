# 🩺 Tu Primera App de IA Multimodal: Asistente Visual de Salud y Nutrición

¡Bienvenido/a! En este proyecto vas a crear y personalizar tu propia aplicación web con **Inteligencia Artificial capaz de ver y analizar imágenes** (IA Multimodal), usando **Google Gemini** y **Gradio**.

> 💡 **¿No sabes programar?** ¡No te preocupes! No necesitas instalar nada en tu computadora ni tener experiencia previa. Sigue estos pasos uno por uno y en pocos minutos tendrás tu app funcionando.

---

## 📦 ¿Qué hay en este proyecto?

Por defecto, la aplicación funciona como un **Asistente Visual de Salud y Nutrición**: subes la foto de un platillo, una etiqueta nutricional o la caja de un medicamento, y la IA te explica qué contiene en lenguaje sencillo. ¡Pero tú podrás cambiarle la personalidad para que analice lo que quieras!

El proyecto contiene 3 archivos principales:
* 📄 **`app.py`**: Es el corazón de la aplicación. Crea la página web donde subes las fotos y contiene las instrucciones (`PERSONALIDAD`) que le dicen a la Inteligencia Artificial cómo debe responder.
* 📋 **`requirements.txt`**: Una pequeña lista con las herramientas necesarias para que la app funcione (`google-genai` para conectarse a Gemini, `gradio` para crear la página web y `pillow` para procesar imágenes).
* 🔍 **`test_models.py`**: Una herramienta opcional de diagnóstico por si quieres verificar qué modelos de Gemini están activos en tu cuenta.

---

## 🚀 Guía paso a paso para ponerlo en marcha

### Paso 1: Abre el proyecto en la nube (Google Cloud Shell)
En lugar de instalar programas en tu computadora, usaremos una computadora virtual gratuita en tu navegador.

1. Haz clic en el siguiente botón para abrir el proyecto directamente en **Google Cloud Shell** (necesitarás iniciar sesión con tu cuenta de Gmail):

   [![Open in Cloud Shell](https://gstatic.com/cloudssh/images/open-btn.svg)](https://shell.cloud.google.com/cloudshell/editor?cloudshell_git_repo=https://github.com/ushieru/first-multimodal-ai-app)
2. Si te pregunta si confías en el repositorio, haz clic en **"Confirmar"** o **"Trust repo"**.
3. Verás la pantalla dividida en dos: arriba un **editor de archivos** (como un bloc de notas) y abajo una **terminal** (una pantalla con letras donde escribiremos comandos).

---

### Paso 2: Consigue tu "llave" gratuita de Inteligencia Artificial (API Key)
Para que tu aplicación pueda hablar con la inteligencia artificial de Google, necesita una llave de acceso personal (llamada *API Key*).

1. Entra a 👉 **[aistudio.google.com](https://aistudio.google.com)** e inicia sesión con tu cuenta de Google.
2. En el menú de la izquierda, haz clic en **"Get API key"** (Obtener clave de API).
3. Haz clic en el botón **"Create API key"** (Crear clave de API) y copia el código largo que aparece.
4. Regresa a la pestaña de **Cloud Shell**, haz clic en la **terminal** (la ventana de abajo) y escribe el siguiente comando reemplazando `PEGA_AQUI_TU_LLAVE` por el código que copiaste (¡conserva las comillas!):

```bash
export GEMINI_API_KEY="PEGA_AQUI_TU_LLAVE"
```

5. Presiona la tecla **Enter** (parecerá que no pasó nada, ¡eso significa que funcionó!).

---

### Paso 3: Instala las herramientas y dale personalidad a tu IA

1. Primero, instalemos las herramientas que necesita la app. Copia y pega este comando en la **terminal** y presiona **Enter**:

```bash
pip install -r requirements.txt
```
*(Espera unos segundos a que terminen de descargarse).*

2. Ahora viene la parte divertida: **personalizar tu IA**.
   * En el panel de archivos (a la izquierda), haz clic en el archivo **`app.py`** para abrirlo.
   * Busca la sección que dice `# --- AQUÍ EDITAN AL ASISTENTE ---` (alrededor de la línea 8).
   * Verás un texto dentro de `PERSONALIDAD = """ ... """`. Por defecto es un orientador de salud y nutrición, pero **puedes borrar ese texto y escribir lo que tú quieras** en español normal.
   * *Ejemplos de ideas:*
     * 🐶 *"Eres un veterinario experto en perros que identifica razas y el estado de ánimo de la mascota en la foto..."*
     * 👗 *"Eres un crítico de moda divertido que da consejos para combinar la ropa de la foto..."*
     * 🌱 *"Eres un experto en plantas que identifica qué planta es y cómo cuidarla..."*
   * *(Opcional)* Si también quieres cambiar el título de la página web, puedes editar los textos de `title` y `description` que están casi al final del archivo (líneas 42 y 43).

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

---

### Paso 5 (Opcional): Publica tu app en Internet con Google Cloud Run 🌐
*(Este paso es solo para quienes tengan una cuenta de Google Cloud con facturación activa y quieran llevarse un enlace público para compartir su app con cualquier persona).*

1. Si tu app sigue encendida en la terminal, deténla presionando `Ctrl + C`.
2. Ejecuta el siguiente comando en la terminal para desplegarla en **Cloud Run**:

```bash
gcloud run deploy mi-app-multimodal --source . --port 8080 --allow-unauthenticated --set-env-vars GEMINI_API_KEY=$GEMINI_API_KEY
```

3. Si te hace preguntas en la terminal (como elegir una región o habilitar servicios), presiona **Enter** para aceptar las opciones por defecto.
4. Al terminar, te dará una dirección web (`Service URL`) que podrás abrir desde cualquier celular o compartir con tus amigos.
