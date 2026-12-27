# 📚 Biblioteca Python

**Wilmer Prada** · Desarrollador Python · Backend y full stack · Madrid

Biblioteca de referencia con los códigos y conceptos que se usan en Python, explicados en español con ejemplos ejecutables y comentados: desde las variables hasta Flask, FastAPI, bases de datos y asyncio.

## Cómo usarla

Cada archivo es independiente y se puede ejecutar directamente:

```bash
python 01-fundamentos/variables_y_tipos.py
python 08-bases-de-datos/sqlite3_crud.py
```

Dentro de cada archivo encontrarás la explicación del tema, la sintaxis, ejemplos prácticos con su salida esperada en comentarios y los errores más comunes. Los ejemplos web (Flask y FastAPI) indican cómo instalar las dependencias con `pip`.

## Índice

### Fundamentos — `01-fundamentos/`

- [variables_y_tipos.py](01-fundamentos/variables_y_tipos.py) — Variables, tipos básicos y conversión de tipos
- [operadores.py](01-fundamentos/operadores.py) — Operadores aritméticos, de comparación y lógicos
- [cadenas_de_texto.py](01-fundamentos/cadenas_de_texto.py) — Cadenas de texto, métodos y f-strings
- [entrada_y_salida.py](01-fundamentos/entrada_y_salida.py) — print() e input()

### Control de flujo — `02-control-de-flujo/`

- [condicionales.py](02-control-de-flujo/condicionales.py) — if / elif / else, ternario y match
- [bucles.py](02-control-de-flujo/bucles.py) — for, while, range, enumerate, zip, break y continue
- [comprensiones.py](02-control-de-flujo/comprensiones.py) — Comprensiones de listas, diccionarios y conjuntos

### Estructuras de datos — `03-estructuras-de-datos/`

- [listas.py](03-estructuras-de-datos/listas.py) — Listas: métodos, ordenación y copias
- [tuplas.py](03-estructuras-de-datos/tuplas.py) — Tuplas y desempaquetado
- [diccionarios.py](03-estructuras-de-datos/diccionarios.py) — Diccionarios clave-valor
- [conjuntos.py](03-estructuras-de-datos/conjuntos.py) — Conjuntos y operaciones entre ellos

### Funciones — `04-funciones/`

- [funciones.py](04-funciones/funciones.py) — Definición, return, alcance y anotaciones
- [argumentos.py](04-funciones/argumentos.py) — Valores por defecto, *args y **kwargs
- [lambda_y_orden_superior.py](04-funciones/lambda_y_orden_superior.py) — Lambda, map, filter y sorted con key
- [decoradores.py](04-funciones/decoradores.py) — Decoradores, functools y caché

### Programación orientada a objetos — `05-poo/`

- [clases_y_objetos.py](05-poo/clases_y_objetos.py) — Clases, constructor y métodos
- [herencia.py](05-poo/herencia.py) — Herencia, super() y polimorfismo
- [metodos_especiales.py](05-poo/metodos_especiales.py) — __str__, __add__, @property y más

### Archivos y errores — `06-archivos-y-errores/`

- [archivos.py](06-archivos-y-errores/archivos.py) — Leer y escribir archivos de texto
- [excepciones.py](06-archivos-y-errores/excepciones.py) — try / except / finally y errores propios
- [json_datos.py](06-archivos-y-errores/json_datos.py) — JSON: guardar y leer datos

### Módulos estándar imprescindibles — `07-modulos-estandar/`

- [os_y_pathlib.py](07-modulos-estandar/os_y_pathlib.py) — Rutas y carpetas con pathlib
- [fechas_datetime.py](07-modulos-estandar/fechas_datetime.py) — Fechas y horas con datetime
- [aleatorio_random.py](07-modulos-estandar/aleatorio_random.py) — Aleatoriedad con random
- [expresiones_regulares.py](07-modulos-estandar/expresiones_regulares.py) — Patrones de texto con re
- [collections_utiles.py](07-modulos-estandar/collections_utiles.py) — Counter, defaultdict, deque y namedtuple

### Bases de datos — `08-bases-de-datos/`

- [sqlite3_crud.py](08-bases-de-datos/sqlite3_crud.py) — SQLite con CRUD completo y consultas seguras

### Desarrollo web — `09-web/`

- [flask_ejemplo.py](09-web/flask_ejemplo.py) — Flask: rutas, JSON y API mínima
- [fastapi_ejemplo.py](09-web/fastapi_ejemplo.py) — FastAPI: validación y documentación automática

### Python avanzado — `10-avanzado/`

- [generadores.py](10-avanzado/generadores.py) — Generadores con yield
- [async_await.py](10-avanzado/async_await.py) — Concurrencia con asyncio
- [clases_de_datos.py](10-avanzado/clases_de_datos.py) — Clases de datos con @dataclass
- [typing_tipos.py](10-avanzado/typing_tipos.py) — Anotaciones de tipos

## Requisitos

- Python 3.10 o superior para la biblioteca completa.
- Flask y FastAPI solo para la sección web: `pip install flask fastapi uvicorn`.

---

© 2026 Wilmer Prada. Todos los derechos reservados.
