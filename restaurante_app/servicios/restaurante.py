from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:

#Servicio encargado de administrar las colecciones de productos y clientes.
#Principio SRP: No interactúa directamente con el usuario por consola.


    def __init__(self) -> None:
        # LSP: Almacena tanto Productos generales como Bebidas en la misma lista
        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> str:
        #Registra un producto o bebida si el código no se repite.
        if self._buscar_producto_por_codigo(producto.codigo) is not None:
            return f"Error: Ya existe un producto con el código {producto.codigo}."
        
        self._productos.append(producto)
        return f'El producto "{producto.nombre}" fue registrado con éxito.'

    def registrar_cliente(self, cliente: Cliente) -> str:
        #Registra un cliente si su identificación no se repite.
        if self._buscar_cliente_por_identificacion(cliente.identificacion) is not None:
            return f"Error: Ya existe un cliente con la identificación {cliente.identificacion}."
            
        self._clientes.append(cliente)
        return f'El cliente "{cliente.nombre}" fue registrado con éxito.'

    def listar_productos(self) -> list[str]:
        #Polimorfismo / LSP: Llama a mostrar_informacion() sin importar 
        #si es un Producto genérico o una Bebida.
        return [prod.mostrar_informacion() for prod in self._productos]

    def listar_clientes(self) -> list[str]:
        return [cli.mostrar_informacion() for cli in self._clientes]

    def _buscar_producto_por_codigo(self, codigo: str) -> Producto | None:
        for prod in self._productos:
            if prod.codigo == codigo:
                return prod
        return None

    def _buscar_cliente_por_identificacion(self, identificacion: str) -> Cliente | None:
        for cli in self._clientes:
            if cli.identificacion == identificacion:
                return cli
        return None