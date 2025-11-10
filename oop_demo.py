# Actividad 2: POO aplicada (clase independiente, sin Flask)
class Producto:
    def __init__(self, nombre: str, precio: float, imagen: str = None):
        self.nombre = nombre
        self.precio = precio
        self.imagen = imagen

    def mostrar_info(self):
        linea = f"Producto: {self.nombre} | Precio: ${self.precio:.2f}"
        if self.imagen:
            linea += f" | Imagen: {self.imagen}"
        print(linea)

if __name__ == "__main__":
    p1 = Producto("Mouse", 9999.99, "mouse.png")
    p2 = Producto("Teclado", 45999.00, "teclado.png")
    p3 = Producto("Auriculares", 24999.50)
    for p in (p1, p2, p3):
        p.mostrar_info()
