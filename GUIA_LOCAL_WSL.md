# Guía para Compilar APK Localmente (Windows + WSL)

Si Google Colab es demasiado lento o prefieres hacerlo en tu máquina, puedes usar WSL (Subsistema de Linux para Windows).

**ADVERTENCIA:** La **primera vez** que ejecutes esto, también tardará bastante (posiblemente más que Colab) porque necesita descargar el SDK y NDK de Android (aprox. 2-3 GB). Las siguientes veces serán mucho más rápidas.

## Paso 1: Abrir WSL
1.  Abre el menú Inicio de Windows.
2.  Escribe `WSL` o `Ubuntu` y abre la terminal.

## Paso 2: Instalar Dependencias (Solo una vez)
Copia y pega estos comandos en tu terminal de WSL (te pedirá tu contraseña de Linux):

```bash
# Actualizar lista de paquetes
sudo apt update

# Instalar herramientas del sistema necesarias
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev

# Instalar Buildozer y Cython
pip3 install --user --upgrade buildozer Cython==0.29.33

# Añadir el directorio de binarios al PATH (por si acaso)
export PATH=$PATH:~/.local/bin
```

## Paso 3: Navegar a tu Proyecto
Desde WSL, tus discos de Windows están montados en `/mnt/`.
Ejecuta este comando para ir a la carpeta de tu proyecto:

```bash
cd /mnt/c/Users/tom_1/.gemini/antigravity/playground/ancient-kuiper/alarm_app
```

## Paso 4: Compilar
Ejecuta el comando de Buildozer:

```bash
~/.local/bin/buildozer -y android debug
```

## Solución de Problemas Comunes en WSL
- **Falta de espacio:** Asegúrate de tener al menos 10GB libres en tu disco C:.
- **Permisos:** Si tienes errores de permisos, no uses `sudo` con buildozer. Buildozer debe correrse como usuario normal.
- **ADB no encontrado:** Si quieres instalar la app directamente al conectar tu móvil por USB, necesitarás instalar `adb` en Windows y configurar WSL para que lo vea, pero es más fácil simplemente copiar el archivo `.apk` generado (en la carpeta `bin`) a tu móvil manualmente.
