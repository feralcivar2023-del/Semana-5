from modelos import a_producto
from modelos import b_cliente
from servicios import restaurante

mi_restaurante = restaurante.Restaurante()

producto1 = a_producto.Producto("Hamburguesa Completa", 5.75, True)
producto2 = a_producto.Producto("Pizza Pepperoni", 9.50, False)

mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)

cliente1 = b_cliente.Cliente("Carlos Andrés", "1234567890")
cliente2 = b_cliente.Cliente("María Fernanda", "0987654321")

mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

mi_restaurante.mostrar_menu()
mi_restaurante.mostrar_clientes()