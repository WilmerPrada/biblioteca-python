"""
Operadores en Python.

Aritméticos:  +  -  *  /  // (división entera)  % (resto)  ** (potencia)
Comparación:  ==  !=  <  >  <=  >=        (devuelven True/False)
Lógicos:      and  or  not
Asignación:   =  +=  -=  *=  /=
Pertenencia:  in / not in
Identidad:    is / is not   (compara si es el MISMO objeto, útil con None)
"""

def main():
    a, b = 17, 5
    print(a + b, a - b, a * b)   # 22 12 85
    print(a / b)                 # 3.4   (siempre float)
    print(a // b)                # 3     (división entera)
    print(a % b)                 # 2     (resto)
    print(2 ** 10)               # 1024  (potencia)

    # Prioridad: ** > * / // % > + -   (usa paréntesis para claridad)
    print(2 + 3 * 4)             # 14
    print((2 + 3) * 4)           # 20

    print(a > b, a == b, a != b)          # True False True
    print(1 < a < 20)                     # True (comparación encadenada)
    print(a > 10 and b < 10)              # True
    print(a < 10 or b < 10)               # True
    print(not True)                       # False

    total = 100
    total += 25                  # equivale a total = total + 25
    total *= 2
    print(total)                 # 250

    print("y" in "python")       # True
    print(3 in [1, 2, 3])       # True
    valor = None
    print(valor is None)         # True (forma correcta de comparar con None)

    # Error común: usar = en vez de == dentro de un if.

if __name__ == "__main__":
    main()
