# Calculadora

Calculadora para Android desarrollada con Python, Kivy y KivyMD. Incluye historial de operaciones.

## Ejecutar en el ordenador

Requiere Python 3.10 o posterior:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Obtener el APK desde GitHub

1. Crea un repositorio vacío en GitHub y conecta esta carpeta:

   ```bash
   git remote add origin https://github.com/USUARIO/REPOSITORIO.git
   git push -u origin main
   ```

2. En la pestaña **Actions**, ejecuta **Build Android APK** con **Run workflow**, o espera a que termine el flujo al subir cambios.
3. Abre la ejecución completada y descarga el artefacto **calculadora-apk**. Contiene el APK de depuración para instalar en un dispositivo Android.

El flujo también se ejecuta en las solicitudes de cambios dirigidas al repositorio.

## Compilar localmente

Buildozer requiere Linux. En Linux (o en Windows mediante WSL configurado), instala Buildozer y sus dependencias y ejecuta:

```bash
buildozer android debug
```

El APK se genera en `bin/`. Para publicar una versión firmada, configura una clave de firma y el proceso de lanzamiento de Android; el APK de este flujo es de depuración.

Antes de publicar la aplicación con un nombre de paquete definitivo, revisa `package.domain` en `buildozer.spec` y cámbialo por un dominio que controles.
