# Cómo exportar tu App a APK (Android)

Dado que estás en Windows, la forma más fácil y confiable de generar el archivo APK es utilizando **Google Colab**. Esto evita tener que instalar y configurar entornos complejos de Linux en tu máquina.

## Opción 1: Google Colab (Recomendada)

1.  **Sube tu proyecto a Google Drive** o ten los archivos `main.py`, `alarm.kv` y `buildozer.spec` a mano.
2.  Abre este [Cuaderno de Google Colab para Buildozer](https://colab.research.google.com/gist/kaustubhgupta/0d06ea84760f65888a2488bd996c0f27/buildozer-kivy-colab.ipynb) (o busca "Buildozer Kivy Colab" en Google).
3.  Sube tus archivos (`main.py`, `alarm.kv`, `buildozer.spec`) al entorno de Colab (en la carpeta de archivos a la izquierda).
4.  Ejecuta las celdas del cuaderno para instalar las dependencias.
5.  Ejecuta el comando de compilación:
    ```bash
    !buildozer android debug
    ```
6.  Una vez termine (puede tardar unos 15-20 minutos la primera vez), encontrarás el archivo `.apk` en la carpeta `bin/`. ¡Descárgalo e instálalo en tu teléfono!

## Opción 2: Usando WSL (Windows Subsystem for Linux)

He detectado que tienes WSL instalado. Si prefieres hacerlo en tu ordenador:

1.  Abre tu terminal de Ubuntu/WSL.
2.  Instala las dependencias necesarias (esto puede tardar):
    ```bash
    sudo apt update
    sudo apt install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
    pip3 install --user --upgrade buildozer Cython==0.29.33
    ```
3.  Navega a la carpeta de tu proyecto (desde WSL, tus discos de Windows están en `/mnt/c/`).
    ```bash
    cd /mnt/c/Users/tom_1/.gemini/antigravity/playground/ancient-kuiper/alarm_app
    ```
4.  Ejecuta Buildozer:
    ```bash
    ~/.local/bin/buildozer android debug
    ```

**Nota**: La primera vez que ejecutes esto, descargará el SDK y NDK de Android, lo cual ocupará varios GBs y tomará tiempo.
