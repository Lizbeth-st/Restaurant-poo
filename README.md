# Sistema básico de gestión de restaurante

**Estudiante:** Nathaly Lizbeth Sarango Troncos
**Asignatura:** Programación Orientada a Objetos – Semana 4

## Descripción
Sistema sencillo en Python que gestiona productos (platos y bebidas), clientes y sus pedidos de un restaurante, aplicando Programación Orientada a Objetos: clases, constructores, atributos, métodos y el método especial `__str__()`.

## Estructura del proyecto
```
restaurante_app/
├── modelos/
│   ├── producto.py     # Clase Producto (código, nombre, categoría, precio)
│   └── cliente.py      # Clase Cliente (datos y pedido)
├── servicios/
│   └── restaurante.py  # Clase Restaurante (administra productos y clientes)
└── main.py             # Punto de arranque: crea objetos y muestra resultados
```
- **modelos:** representan las entidades del sistema.
- **servicios:** contiene la lógica que gestiona las operaciones.
- **main.py:** coordina la ejecución y demuestra el funcionamiento.

## Ejecución
```
cd restaurante_app
python main.py
```

## Reflexión
Modularizar el software permite organizar el código en partes pequeñas y con una función clara. Al separar responsabilidades (modelos, servicios y programa principal), el código es más fácil de leer, probar, corregir y ampliar sin afectar el resto del sistema. También facilita el trabajo en equipo y la reutilización de las clases.
