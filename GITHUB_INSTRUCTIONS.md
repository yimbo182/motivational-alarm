# Cómo subir tu proyecto a GitHub

He inicializado un repositorio Git local en tu carpeta. Ahora solo necesitas conectarlo con GitHub.

## Paso 1: Crear un repositorio en GitHub
1.  Ve a [github.com/new](https://github.com/new).
2.  Ponle un nombre (ej: `motivational-alarm`).
3.  Déjalo como **Público**.
4.  **NO** marques ninguna casilla de "Initialize this repository with..." (ni README, ni .gitignore, ni License).
5.  Haz clic en **Create repository**.

## Paso 2: Conectar y subir
Copia los comandos que te aparecerán en la sección **"…or push an existing repository from the command line"**. Serán algo así:

```bash
git remote add origin https://github.com/yimbo182/motivational-alarm.git
git branch -M main
git push -u origin main
```

Ejecuta esos comandos en tu terminal (dentro de la carpeta del proyecto).

## Paso 3: (Opcional) Automatizar la creación de APK con GitHub Actions
Si subes el código a GitHub, puedes configurar una "Action" para que GitHub cree el APK automáticamente cada vez que hagas un cambio, sin necesidad de usar Google Colab manualmente.

Si te interesa esto, avísame y te creo el archivo de configuración `.github/workflows/build.yml`.
