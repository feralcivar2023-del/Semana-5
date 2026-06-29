📋 Proyecto: Gestión de Restaurante
 
👤 Nombre completo del estudiante
 
María Fernanda Alcivar Carrillo

Materia: Programación / Tecnologías de la Información Semana: 4
 
 
📋 Descripción del sistema
 
Sistema desarrollado en Python para la gestión básica de un restaurante. Permite crear objetos de tipo  Producto  y  Cliente , almacenarlos en listas y mostrar la información de forma ordenada en consola. El proyecto aplica conceptos de Programación Orientada a Objetos y estructura modular.
 
📂 Estructura del proyecto
 El código está organizado en carpetas y archivos con una función definida:
  
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── a_producto.py   
│   └── b_cliente.py    
├── servicios/
│   ├── __init__.py
│   └── restaurante.py   
├── main.py              
└── README.md
 
 
* modelos: Contiene las clases base con sus atributos y métodos.
*servicios: Contiene la clase que administra las listas y las operaciones.
 *main: Punto de entrada del programa donde se crean y muestran los datos.
 
 
 
📊 Tipos de datos utilizados
 
En las clases se utilizaron los siguientes tipos de datos:
 
 *str  (Cadena de texto): Para almacenar nombres, cédulas y descripciones.
*float  (Decimal): Para manejar los precios de los productos con precisión.
* bool  (Booleano): Para indicar estados como disponibilidad (True/False).
 *list  (Lista): Utilizadas en la clase  Restaurante  para almacenar colecciones de objetos.
 
 
 
🤔 Reflexión
 
El uso de identificadores descriptivos es fundamental porque hace que el código sea legible y fácil de entender, no solo para quien lo escribe sino para cualquier persona que lo revise. Elegir correctamente los tipos de datos ( str ,  float ,  bool ,  list ) asegura que la información se almacene y procese de manera eficiente y sin errores. Trabajar con una estructura modular permite organizar el proyecto, reutilizar código y mantener el orden, lo cual es esencial para desarrollar programas profesionales y escalables.

🖥️ Resulrado al ejecutar 
Al correr el programa en la terminal se visualiza lo siguiente 

--- MENÚ DEL RESTAURANTE ---
Hamburguesa Completa - $5.75 - Disponible 
Pizza Pepperoni - $9.50 - No disponible 

--- CLIENTES REGISTRADOS ---
Cliente: Carlos Andrés (Cédula: 1234567890)
Cliente: María Fernanda (Cédula: 0987654321)
 