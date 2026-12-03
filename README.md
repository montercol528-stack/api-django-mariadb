# API Django REST Framework con MariaDB

Finalidad: backend de una aplicación desarrollada con Django REST Framework y MariaDB.

Requisitos generales: Git, Python, MariaDB y las dependencias de requirements.txt.

Configuración: copiar la estructura de .env.example a un archivo .env local y completar valores privados.

Importante: no versionar .env, .venv, contraseñas ni datos sensibles.


## Ejecución local

1. Crear y activar el entorno virtual: `python -m venv .venv` y `.venv\Scripts\activate.bat`
2. Instalar dependencias: `python -m pip install -r requirements.txt`
3. Crear el archivo `.env` a partir de `.env.example` y completar los valores privados.
4. Iniciar el servidor: `python manage.py runserver`

La API queda disponible en http://127.0.0.1:8000/api/