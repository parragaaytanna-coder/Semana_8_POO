from modelos.producto import Producto

class Bebida(Producto):

#Representa una bebida en el restaurante.
#Principio OCP: Amplía el sistema mediante herencia sin alterar la lógica base.

    def __init__(
        self, 
        codigo: str, 
        nombre: str, 
        categoria: str, 
        precio: float, 
        tamano: str
    ) -> None:
        super().__init__(codigo, nombre, categoria, precio)
        self._tamano = tamano

    @property
    def tamano(self) -> str:
        return self._tamano

    def mostrar_informacion(self) -> str:
    #Polimorfismo: Devuelve los datos específicos de la bebida.
        return (
            f"[Bebida] Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | "
            f"Tamaño: {self.tamano}"
        )