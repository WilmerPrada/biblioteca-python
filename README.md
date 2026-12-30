[🌐 Traducir al español](https://translate.google.com/translate?sl=en&tl=es&u=https://github.com/WilmerPrada/biblioteca-python/blob/main/README.md)

# 📚 Python Library

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Topics](https://img.shields.io/badge/topics-fundamentals%20%C2%B7%20OOP%20%C2%B7%20Flask%20%C2%B7%20FastAPI%20%C2%B7%20asyncio%20%C2%B7%20pytest-green) ![Updated daily](https://img.shields.io/badge/updated-daily-orange)

**Wilmer Prada** · Python Developer · Backend & Full Stack · Madrid

A reference library with the code and concepts used in Python, explained with runnable, commented examples: from variables to Flask, FastAPI, databases and asyncio.

## How to use it

Each file is standalone and can be run directly:

```bash
python 01-fundamentos/variables_y_tipos.py
python 07-modulos-estandar/itertools_tools.py
python 08-bases-de-datos/sqlite3_crud.py
python 11-testing/pytest_testing.py
```

Inside each file you will find an explanation of the topic, the syntax, practical examples with their expected output in comments, and the most common mistakes. The web examples (Flask and FastAPI) explain how to install the dependencies with `pip`.

## Index

### Fundamentals — `01-fundamentos/`

- [variables_y_tipos.py](01-fundamentos/variables_y_tipos.py) — Variables, basic types and type conversion
- [operadores.py](01-fundamentos/operadores.py) — Arithmetic, comparison and logical operators
- [cadenas_de_texto.py](01-fundamentos/cadenas_de_texto.py) — Strings, methods and f-strings
- [entrada_y_salida.py](01-fundamentos/entrada_y_salida.py) — print() and input()

### Control flow — `02-control-de-flujo/`

- [condicionales.py](02-control-de-flujo/condicionales.py) — if / elif / else, ternary operator and match
- [bucles.py](02-control-de-flujo/bucles.py) — for, while, range, enumerate, zip, break and continue
- [comprensiones.py](02-control-de-flujo/comprensiones.py) — List, dictionary and set comprehensions

### Data structures — `03-estructuras-de-datos/`

- [listas.py](03-estructuras-de-datos/listas.py) — Lists: methods, sorting and copies
- [tuplas.py](03-estructuras-de-datos/tuplas.py) — Tuples and unpacking
- [diccionarios.py](03-estructuras-de-datos/diccionarios.py) — Key-value dictionaries
- [conjuntos.py](03-estructuras-de-datos/conjuntos.py) — Sets and operations between them

### Functions — `04-funciones/`

- [funciones.py](04-funciones/funciones.py) — Definition, return, scope and annotations
- [argumentos.py](04-funciones/argumentos.py) — Default values, *args and **kwargs
- [lambda_y_orden_superior.py](04-funciones/lambda_y_orden_superior.py) — Lambda, map, filter and sorted with key
- [decoradores.py](04-funciones/decoradores.py) — Decorators, functools and caching

### Object-oriented programming — `05-poo/`

- [clases_y_objetos.py](05-poo/clases_y_objetos.py) — Classes, constructor and methods
- [herencia.py](05-poo/herencia.py) — Inheritance, super() and polymorphism
- [metodos_especiales.py](05-poo/metodos_especiales.py) — __str__, __add__, @property and more

### Files and errors — `06-archivos-y-errores/`

- [archivos.py](06-archivos-y-errores/archivos.py) — Reading and writing text files
- [excepciones.py](06-archivos-y-errores/excepciones.py) — try / except / finally and custom errors
- [json_datos.py](06-archivos-y-errores/json_datos.py) — JSON: saving and loading data
- [csv_files.py](06-archivos-y-errores/csv_files.py) — CSV files with the csv module: DictReader, DictWriter and European `;` format

### Essential standard modules — `07-modulos-estandar/`

- [os_y_pathlib.py](07-modulos-estandar/os_y_pathlib.py) — Paths and folders with pathlib
- [fechas_datetime.py](07-modulos-estandar/fechas_datetime.py) — Dates and times with datetime
- [aleatorio_random.py](07-modulos-estandar/aleatorio_random.py) — Randomness with random
- [expresiones_regulares.py](07-modulos-estandar/expresiones_regulares.py) — Text patterns with re
- [collections_utiles.py](07-modulos-estandar/collections_utiles.py) — Counter, defaultdict, deque and namedtuple
- [itertools_tools.py](07-modulos-estandar/itertools_tools.py) — itertools: count, cycle, chain, islice, accumulate, pairwise, product, permutations, combinations and groupby

### Databases — `08-bases-de-datos/`

- [sqlite3_crud.py](08-bases-de-datos/sqlite3_crud.py) — SQLite with full CRUD and safe queries

### Web development — `09-web/`

- [flask_ejemplo.py](09-web/flask_ejemplo.py) — Flask: routes, JSON and a minimal API
- [fastapi_ejemplo.py](09-web/fastapi_ejemplo.py) — FastAPI: validation and automatic documentation

### Advanced Python — `10-avanzado/`

- [generadores.py](10-avanzado/generadores.py) — Generators with yield
- [async_await.py](10-avanzado/async_await.py) — Concurrency with asyncio
- [clases_de_datos.py](10-avanzado/clases_de_datos.py) — Data classes with @dataclass
- [typing_tipos.py](10-avanzado/typing_tipos.py) — Type annotations

### Testing — `11-testing/`

- [pytest_testing.py](11-testing/pytest_testing.py) — Testing with pytest: assert, pytest.raises, parametrize, fixtures and float comparisons (also runs without pytest installed)

## Requirements

- Python 3.10 or higher for the complete library.
- Flask and FastAPI only for the web section: `pip install flask fastapi uvicorn`.
- pytest only for the testing section: `pip install pytest`.

---

© 2026 Wilmer Prada. All rights reserved.
