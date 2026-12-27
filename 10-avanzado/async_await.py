"""
async/await: concurrencia para tareas de entrada/salida
(peticiones web, archivos, bases de datos) sin bloquear el programa.

async def define una corrutina; await espera sin bloquear;
asyncio.gather ejecuta varias a la vez.
"""
import asyncio
import time

async def descargar(nombre, segundos):
    print(f"Empieza {nombre}")
    await asyncio.sleep(segundos)      # simula esperar a la red
    print(f"Termina {nombre}")
    return f"datos de {nombre}"

async def main_async():
    inicio = time.perf_counter()
    # Las tres descargas ocurren "a la vez": total ~2s, no 1+2+1=4s
    resultados = await asyncio.gather(
        descargar("A", 1),
        descargar("B", 2),
        descargar("C", 1),
    )
    print(resultados)
    print(f"Tiempo total: {time.perf_counter() - inicio:.1f}s")

def main():
    asyncio.run(main_async())

if __name__ == "__main__":
    main()
