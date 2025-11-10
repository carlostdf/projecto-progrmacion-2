from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func
import os

# ---------- Config ----------
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///productos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'dev'  # para flash messages en local
db = SQLAlchemy(app)

# ---------- Modelo (SQLAlchemy) ----------
class Producto(db.Model):
    __tablename__ = "productos"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(120), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    imagen = db.Column(db.String(255), nullable=True)

    def __repr__(self):
        return f"<Producto {self.id} {self.nombre} ${self.precio}>"

# ---------- Rutas ----------
@app.route("/")
def home():
    return redirect(url_for("listar_productos"))

@app.route("/nuevo", methods=["GET", "POST"])
def nuevo_producto():
    if request.method == "POST":
        nombre = (request.form.get("nombre") or "").strip()
        precio_raw = (request.form.get("precio") or "").strip()
        imagen = (request.form.get("imagen") or "").strip()

        # Validaciones mínimas
        errors = []
        if not nombre:
            errors.append("El nombre es obligatorio.")
        try:
            precio = float(precio_raw)
            if precio < 0:
                errors.append("El precio no puede ser negativo.")
        except ValueError:
            errors.append("El precio debe ser numérico.")

        if errors:
            for e in errors:
                flash(e, "danger")
            # Re-render con los datos ya escritos
            return render_template("nuevo.html", nombre=nombre, precio=precio_raw, imagen=imagen)

        prod = Producto(nombre=nombre, precio=precio, imagen=imagen or None)
        db.session.add(prod)
        db.session.commit()
        flash("Producto creado con éxito.", "success")
        return redirect(url_for("listar_productos"))

    return render_template("nuevo.html")

@app.route("/productos")
def listar_productos():
    productos = Producto.query.order_by(Producto.id.desc()).all()
    total = db.session.query(func.count(Producto.id)).scalar() or 0
    return render_template("productos.html", productos=productos, total=total)

@app.route("/eliminar/<int:pid>", methods=["POST"])
def eliminar(pid):
    prod = Producto.query.get_or_404(pid)
    db.session.delete(prod)
    db.session.commit()
    flash("Producto eliminado.", "warning")
    return redirect(url_for("listar_productos"))

# Ruta utilitaria: crear BD y seed
@app.route("/initdb")
def initdb():
    db.create_all()
    if Producto.query.count() == 0:
        demo = [
            Producto(nombre="Mouse inalámbrico", precio=9999.99, imagen="https://picsum.photos/seed/mouse/300/200"),
            Producto(nombre="Teclado mecánico", precio=45999.0, imagen="https://picsum.photos/seed/keyboard/300/200"),
            Producto(nombre="Auriculares", precio=24999.5, imagen="https://picsum.photos/seed/headphones/300/200"),
        ]
        db.session.add_all(demo)
        db.session.commit()
    return "Base creada y con datos demo. Ir a /productos"

if __name__ == "__main__":
    # Permite 'python app.py' para desarrollo local
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
