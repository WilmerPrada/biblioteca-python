"""
Expresiones regulares (re): buscar patrones en texto.

Patrones frecuentes:
    \\d dígito   \\w letra/número/_   \\s espacio   . cualquier carácter
    + una o más   * cero o más   ? opcional   {n,m} entre n y m
    ^ inicio      $ final         [abc] un carácter del conjunto
"""
import re

def main():
    texto = "Contacta en hola@ejemplo.com o ventas@tienda.es, tel 612345678"

    correos = re.findall(r"[\w.]+@[\w.]+\.\w+", texto)
    print(correos)                     # ['hola@ejemplo.com', 'ventas@tienda.es']

    telefono = re.search(r"\d{9}", texto)
    print(telefono.group())            # 612345678

    # Validar un formato completo
    def es_codigo_postal(valor):
        return bool(re.fullmatch(r"\d{5}", valor))
    print(es_codigo_postal("28903"), es_codigo_postal("2890"))

    # Sustituir con patrón
    print(re.sub(r"\d+", "#", "pedido 123 de 45 euros"))  # pedido # de # euros

    # Grupos de captura
    m = re.match(r"(\d{2})/(\d{2})/(\d{4})", "27/12/2026")
    print(m.groups())                  # ('27', '12', '2026')

    # Consejo: usa cadenas crudas r"..." para evitar escapes raros.

if __name__ == "__main__":
    main()
