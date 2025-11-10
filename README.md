# Mini proyecto: Flask + Jinja2 + Bootstrap + SQLAlchemy

## Cómo correrlo (modo desarrollo)

1) Crear y activar un entorno virtual (opcional pero recomendado):

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate
```

2) Instalar dependencias:

```bash
pip install -r requirements.txt
```

3) Ejecutar app y crear la BD de prueba:

```bash
python app.py
# En el navegador: http://127.0.0.1:5000/initdb
# Luego ver productos en: http://127.0.0.1:5000/productos
```

## Rutas

- `/nuevo`  → Formulario para crear productos
- `/productos` → Listado + botón eliminar (POST a `/eliminar/<id>`)
- `/initdb` → Inicializa la BD y agrega 3 productos demo

## SQLAlchemy modelo

```python
class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(120), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    imagen = db.Column(db.String(255), nullable=True)
```

## Seguridad (hash de contraseñas, concepto)
Si en el futuro agregas usuarios, usa:

```python
from werkzeug.security import generate_password_hash, check_password_hash
hash_pwd = generate_password_hash("secreto")
check_password_hash(hash_pwd, "secreto")  # True/False
```

## Distribución con PyInstaller (opcional)
Empaquetado básico:

```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile app.py
# El ejecutable queda en dist/
```

## Git & GitHub (guía express)
```bash
git init
git add .
git commit -m "Primer commit: proyecto base"
git branch -M main
git remote add origin https://github.com/USUARIO/REPO.git
git push -u origin main
```
