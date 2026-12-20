# Gestión de restaurante con Python

**Estudiante:** LUIS ALBERTO CASTRO PEREZ 
**Asignatura:** Programación Orientada a Objetos · Semana 4

El programa registra productos y clientes del restaurante El Manglar.
Simula cómo se agota una bebida y cómo una clienta cambia su teléfono.
Los datos se mantienen en memoria durante la ejecución.

## Organización

Dentro de `restaurante_app` hay cuatro archivos de Python.

- `modelos/producto.py` define los productos del menú y permite marcarlos como agotados.
- `modelos/cliente.py` guarda los datos del cliente y permite cambiar su teléfono.
- `servicios/restaurante.py` registra y muestra los productos y clientes.
- `main.py` ejecuta el ejemplo.

## Ejecución

Con Python 3 instalado, abre una terminal en la carpeta del README y ejecuta

```bash
python restaurante_app/main.py
```

Al final, el jugo de mora aparece agotado y el teléfono de Ana cambia de `0900000001` a `0900000003`.

## Reflexión sobre la modularización
Organizar el proyecto en `modelos`, `servicios` y `main.py` separa las responsabilidades: las clases de `modelos` representan los datos del restaurante (`Producto` y `Cliente`), la clase de `servicios` administra el registro y las operaciones del sistema, mientras que `main.py` solo crea los objetos y ordena la ejecución. Esta división hace el código más fácil de leer, depurar y reutilizar: si se modifica un detalle de una clase, el resto del proyecto no se ve afectado. Las importaciones conectan los módulos sin duplicar lógica, demostrando que modularizar el software facilita el trabajo en equipo y el crecimiento ordenado del sistema.

