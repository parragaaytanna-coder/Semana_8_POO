# Sistema de Gestión de Restaurante (`restaurante_app`)

**Estudiante:** Aytanna Scarleth Párraga Lobato  
**Asignatura:** Programación Orientada a Objetos  
**Semana:** Semana 8 - Taller Práctico  

---

## 1. Descripción del Sistema
Este sistema es una aplicación de consola modular desarrollada en Python para la gestión básica de un restaurante. Permite registrar y listar de manera interactiva productos generales (como platos o postres), bebidas con especificaciones de tamaño/envase y clientes. El objetivo principal es estructurar un software escalable implementando los principios de diseño SOLID y una separación de responsabilidades limpia.

---

## 2. Estructura del Proyecto
El proyecto respeta la organización modular por capas solicitada:

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py

3. Responsabilidad de cada Clase
Capa de Modelos (modelos/)
Producto (Clase Abstracta - ABC): Define los atributos base y comunes de cualquier artículo vendible en el restaurante (código, nombre, categoría, precio) y establece el contrato obligatorio para el método polimórfico mostrar_informacion().

-ProductoGenerico (en main.py): Clase concreta que extiende a Producto para representar alimentos generales o platos que no tienen propiedades especiales.

-Bebida: Clase hija que hereda de Producto y extiende su funcionalidad agregando el atributo específico de tamano. Sobrescribe mostrar_informacion().

-Cliente: Modela exclusivamente los datos de los usuarios del restaurante (identificación, nombre, correo).

Capa de Servicios (servicios/)
Restaurante: Es el núcleo del negocio. Administra internamente las colecciones de productos y clientes, aplica las validaciones contra códigos o identificaciones duplicadas y expone los servicios de registro y listado. No maneja interacción con la consola (print o input).

Orquestador Principal
main.py: Es el punto de entrada de la aplicación. Maneja de forma exclusiva la interfaz de usuario por consola (menú iterativo, captura de datos mediante input(), control de errores de tipeo y pausas de pantalla) y delega las operaciones lógicas al servicio Restaurante.

4. Relación entre Producto y Bebida (Herencia y Polimorfismo)
La relación entre Producto y Bebida es una relación de herencia de tipo "Es-Un" (una bebida es un producto del restaurante).

Bebida hereda los atributos base de código, nombre, categoría y precio a través del método super().__init__(), lo que permite que el servicio Restaurante las almacene y procese juntas en una única colección genérica (list[Producto]).

Al momento de listar, se aprovecha el Polimorfismo: el servicio invoca el método común mostrar_informacion() y cada objeto responde dinámicamente con su propio formato (la bebida incluyendo su tamaño y el producto general con sus campos estándar) sin que el sistema requiera validar manualmente el tipo de objeto.

5. Principios SOLID Aplicados
S — Responsabilidad Única (SRP): Cada clase tiene una única razón para cambiar. Los modelos solo estructuran datos, el servicio Restaurante manipula las colecciones de negocio sin saber si existe una consola, y main.py gestiona la interacción con el usuario sin conocer cómo se guardan o validan internamente los datos.

O — Abierto/Cerrado (OCP): El diseño está abierto a la extensión pero cerrado a la modificación. Si mañana el restaurante desea agregar una nueva entidad como "Combos con Descuento", basta con crear un nuevo modelo que herede de Producto e implementar su método mostrar_informacion(). El servicio Restaurante no sufrirá ningún cambio en sus métodos de registro o listado.

L — Sustitución de Liskov (LSP): La clase abstracta Producto define un contrato estricto a través del decorador @abstractmethod. Cualquier clase hija (Bebida o ProductoGenerico) puede sustituir a la clase base en la lista del restaurante sin romper la aplicación ni generar errores en el flujo de ejecución.

6. Instrucciones de Ejecución
Para iniciar el sistema, abre tu terminal dentro de la carpeta raíz del proyecto (restaurante_app/) y ejecuta el siguiente comando:

Bash
python main.py
Flujo en Consola:
Utiliza las opciones 1, 2 y 3 para ingresar datos al sistema. El programa validará que no dupliques códigos de barras o cédulas de clientes.

Utiliza las opciones 4 y 5 para visualizar los reportes formateados. Las pantallas se pausarán con un mensaje de confirmación para que analices el listado antes de refrescar el menú.

Ingresa una opción no válida (como el 8 o pulsar Enter vacío) para comprobar el sistema interactivo de captura de excepciones.

Presiona 6 para cerrar el programa de forma segura.

7. Reflexión sobre la Mantenibilidad del Software
Diseñar proyectos bajo principios de mantenibilidad y modularidad es la diferencia entre construir un sistema duradero o un código frágil que colapsará ante el primer cambio. En entornos reales de desarrollo, los requerimientos del cliente mutan constantemente.

Si acoplamos la lógica de negocio con la interfaz gráfica o de consola, modificar el diseño visual nos obligaría a reescribir las bases de datos. Al separar el software en módulos independientes y respetar contratos SOLID, garantizamos que el código sea testeable, fácil de entender por nuevos desarrolladores y que las extensiones futuras se realicen de manera segura y limpia, reduciendo drásticamente los costos de soporte técnico.
