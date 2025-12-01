# Guía Paso a Paso para Exportar APK usando Google Colab

Sigue estos pasos detallados para convertir tu código Python/Kivy en una aplicación Android (.apk) utilizando Google Colab.

## Paso 1: Preparar tus archivos
Asegúrate de tener localizados estos 3 archivos en tu computadora:
1.  `main.py`
2.  `alarm.kv`
3.  `buildozer.spec`

(Están en la carpeta: `c:\Users\tom_1\.gemini\antigravity\playground\ancient-kuiper\alarm_app`)

## Paso 2: Abrir Google Colab
1.  Ve a [Google Colab](https://colab.research.google.com/).
2.  Haz clic en **"Nuevo cuaderno"** (New Notebook) en la ventana emergente o en el menú `Archivo > Nuevo cuaderno`.

## Paso 3: Subir tus archivos
1.  En la barra lateral izquierda de Colab, haz clic en el icono de la **Carpeta** (Archivos).
2.  Espera a que se conecte y aparezca la estructura de carpetas (verás una carpeta `sample_data`).
3.  Haz clic en el icono de **"Subir al almacenamiento de sesión"** (una hoja de papel con una flecha hacia arriba) o simplemente arrastra tus 3 archivos (`main.py`, `alarm.kv`, `buildozer.spec`) desde tu carpeta de Windows hacia esa zona gris en la izquierda de Colab.
4.  Acepta la advertencia de que los archivos se borrarán al terminar la sesión.

## Paso 4: Instalar Buildozer y Dependencias
Copia y pega el siguiente código en la primera celda de código (el recuadro gris con un botón de "Play") y ejecútalo (clic en el botón Play):

```python
!pip install buildozer cython==0.29.33
!sudo apt-get install -y \
    python3-pip \
    build-essential \
    git \
    python3 \
    python3-dev \
    ffmpeg \
    libsdl2-dev \
    libsdl2-image-dev \
    libsdl2-mixer-dev \
    libsdl2-ttf-dev \
    libportmidi-dev \
    libswscale-dev \
    libavformat-dev \
    libavcodec-dev \
    zlib1g-dev \
    libffi-dev \
    libssl-dev \
    autoconf \
    libtool \
    pkg-config

```

Espera a que termine (verás un check verde o dejará de girar).

## Paso 5: Iniciar la Compilación
Añade una nueva celda de código (botón `+ Código` arriba) o usa la siguiente, pega esto y ejecútalo:

```bash
!buildozer android debugy
```

1.  **Importante**: Durante este proceso, te pedirá que aceptes los términos de la licencia de Android SDK.
2.  Verás algo como: `Do you accept the license 'android-sdk-license-...' [y/n]`.
3.  Haz clic en el cuadro de texto que aparecerá debajo de la salida, escribe `y` y presiona **Enter**.
4.  Este proceso tardará entre **15 y 20 minutos**. ¡Ten paciencia! Verás muchas líneas de texto pasando.

## Paso 6: Descargar tu APK
1.  Cuando termine, verás un mensaje de éxito al final.
2.  En la barra lateral izquierda (Archivos), actualiza la vista (icono de carpeta con flecha circular) si es necesario.
3.  Verás una nueva carpeta llamada `bin`.
4.  Abre la carpeta `bin` y encontrarás tu archivo `.apk` (por ejemplo: `motivationalalarm-0.1-debug.apk`).
5.  Haz clic derecho sobre el archivo `.apk` y selecciona **Descargar**.

## Paso 7: Instalar en tu teléfono
1.  Envía ese archivo APK a tu teléfono (por USB, Google Drive, WhatsApp, etc.).
2.  Ábrelo en tu teléfono.
3.  Android te pedirá permiso para instalar aplicaciones de fuentes desconocidas. Acepta y continúa.
4.  ¡Listo! Tu alarma motivacional está instalada.
