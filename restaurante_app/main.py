# Importamos las clases desde sus módulos
from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    restaurante = Restaurante("El Manglar")

    restaurante.agregar_producto(Producto("Encebollado", "Plato", 3.50))
    bebida = Producto("Jugo de mora", "Bebida", 1.25)
    restaurante.agregar_producto(bebida)

    ana = Cliente("C01", "Ana Vera", "0900000001")
    restaurante.registrar_cliente(ana)
    restaurante.registrar_cliente(Cliente("C02", "Luis Paz", "0900000002"))

    print(restaurante)
    print("\n--- Datos iniciales ---")
    print(bebida)
    print(ana)

    bebida.marcar_agotado()
    ana.actualizar_telefono("0900000003")

    print("\n--- Menú actualizado ---")
    restaurante.listar_productos()
    print("\n--- Clientes registrados ---")
    restaurante.listar_clientes()


if __name__ == "__main__":
    main()
