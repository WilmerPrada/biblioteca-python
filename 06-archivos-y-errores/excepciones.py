"""
Excepciones: manejar errores con try / except / else / finally.

Captura solo los errores que esperas y sé específico: un except genérico
oculta fallos reales. raise lanza errores propios.
"""

def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b

def main():
    try:
        resultado = dividir(10, 0)
    except ValueError as error:
        print("Error controlado:", error)
    else:
        print("Resultado:", resultado)  # solo si no hubo error
    finally:
        print("Esto se ejecuta siempre")

    # Varios tipos de error
    for texto in ("42", "hola", None):
        try:
            print(int(texto))
        except (ValueError, TypeError):
            print(f"No se pudo convertir: {texto!r}")

    # Excepción personalizada
    class SaldoInsuficiente(Exception):
        pass

    try:
        raise SaldoInsuficiente("Faltan 20 €")
    except SaldoInsuficiente as e:
        print("Excepción propia:", e)

if __name__ == "__main__":
    main()
