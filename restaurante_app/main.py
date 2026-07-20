from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


class ProductoGenerico(Producto):
#Clase concreta para productos generales del restaurante (platos, postres, etc.)
#que no son bebidas.

    def mostrar_informacion(self) -> str:
        return (
            f"[Producto] Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f}"
        )


def mostrar_menu() -> None:
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE          ")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")


def registrar_producto(servicio: Restaurante) -> None:
    print("\n--- REGISTRO DE PRODUCTO ---")
    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()
    
    try:
        precio = float(input("Precio: ").strip())
    except ValueError:
        print("Error: El precio debe ser un número válido.")
        return

    producto = ProductoGenerico(codigo, nombre, categoria, precio)
    resultado = servicio.registrar_producto(producto)
    print(f"\n{resultado}")


def registrar_bebida(servicio: Restaurante) -> None:
    print("\n--- REGISTRO DE BEBIDA ---")
    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()
    
    try:
        precio = float(input("Precio: ").strip())
    except ValueError:
        print("Error: El precio debe ser un número válido.")
        return
        
    tamano = input("Tamaño / Presentación (ej. 500ml): ").strip()

    bebida = Bebida(codigo, nombre, categoria, precio, tamano)
    resultado = servicio.registrar_producto(bebida)
    print(f"\n{resultado}")


def registrar_cliente(servicio: Restaurante) -> None:
    print("\n--- REGISTRO DE CLIENTE ---")
    identificacion = input("Identificación: ").strip()
    nombre = input("Nombre: ").strip()
    correo = input("Correo: ").strip()

    cliente = Cliente(identificacion, nombre, correo)
    resultado = servicio.registrar_cliente(cliente)
    print(f"\n{resultado}")


def listar_productos(servicio: Restaurante) -> None:
    productos = servicio.listar_productos()
    print("\n========================================")
    print("        PRODUCTOS REGISTRADOS           ")
    print("========================================")
    if not productos:
        print("No hay productos registrados en el sistema.")
    else:
        for info in productos:
            print(info)
    input("\nPresione Enter para continuar...")


def listar_clientes(servicio: Restaurante) -> None:
    clientes = servicio.listar_clientes()
    print("\n========================================")
    print("         CLIENTES REGISTRADOS           ")
    print("========================================")
    if not clientes:
        print("No hay clientes registrados en el sistema.")
    else:
        for info in clientes:
            print(info)
    input("\nPresione Enter para continuar...")


def main() -> None:
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            registrar_bebida(restaurante)
        elif opcion == "3":
            registrar_cliente(restaurante)
        elif opcion == "4":
            listar_productos(restaurante)
        elif opcion == "5":
            listar_clientes(restaurante)
        elif opcion == "6":
            print("\nPrograma finalizado. ¡Hasta luego!")
            break
        else:
            print("\n[!] Opción no válida. Por favor, seleccione un número del 1 al 6.")
            input("Presione Enter para intentar de nuevo...")

if __name__ == "__main__":
    main()