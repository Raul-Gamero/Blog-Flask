# Blog simple con Flask (sin base de datos)

Proyecto de ejemplo: un blog hecho con Flask donde los usuarios pueden crear publicaciones y añadir comentarios/resenas. No usa una base de datos real: los datos se guardan en `data.json` para simular el almacenamiento.

Requisitos
- Python 3.8+
- `virtualenv` o `venv` recomendado

Instalación (PowerShell)

```powershell
cd "C:\Users\raula\OneDrive\Documenten\voyage\Full Stack Developer\Pixel-Pro\Flask\Blog"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Ejecutar la aplicación

```powershell
python app.py
# o
# set FLASK_APP=app.py; flask run
```

La app se ejecutará en `http://127.0.0.1:5000`.

Notas sobre almacenamiento
- `data.json` actúa como almacenamiento simulado. Los cambios (nuevos posts y comentarios) se guardan directamente en ese archivo.
- No es seguro para producción ni concurrente; es sólo para demostración/local.

Estructura de archivos
- `app.py` – aplicación Flask
- `templates/` – plantillas HTML
- `static/style.css` – estilos básicos
- `data.json` – datos simulados

Mejoras posibles
- Reemplazar `data.json` por una base de datos real (SQLite, PostgreSQL, etc.)
- Añadir validación/filtrado más robusto
- Añadir paginación y autenticación de usuarios
