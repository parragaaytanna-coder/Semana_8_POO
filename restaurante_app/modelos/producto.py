from abc import ABC, abstractmethod

class Producto(ABC):
#Clase base para los productos administrados por el restaurante.
#Principio OCP: El sistema puede incorporar nuevos tipos de productos
#mediante nuevas clases hijas sin modificar esta estructura.
    

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float) -> None:
        self._codigo = codigo
        self._nombre = nombre
        self._categoria = categoria
        self._precio = precio

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def categoria(self) -> str:
        return self._categoria

    @property
    def precio(self) -> float:
        return self._precio

    @abstractmethod
    def mostrar_informacion(self) -> str:
    
#Principio LSP: Cualquier clase hija debe poder utilizarse como un producto
#y proporcionar su información de manera coherente.
        pass