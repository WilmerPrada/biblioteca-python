"""
Herencia: una clase hija reutiliza y amplía una clase padre.

super() llama a métodos del padre. La sobrescritura (override) redefine
un método en la hija. isinstance() comprueba el tipo de un objeto.
"""

class Vehiculo:
    def __init__(self, marca, ruedas):
        self.marca = marca
        self.ruedas = ruedas

    def describir(self):
        return f"{self.marca} con {self.ruedas} ruedas"

    def arrancar(self):
        return "El vehículo arranca"

class Coche(Vehiculo):
    def __init__(self, marca, puertas):
        super().__init__(marca, ruedas=4)   # reutiliza el constructor padre
        self.puertas = puertas

    def arrancar(self):                     # sobrescritura
        return "El coche arranca con llave electrónica"

class Moto(Vehiculo):
    def __init__(self, marca):
        super().__init__(marca, ruedas=2)

def main():
    vehiculos = [Coche("Seat", 5), Moto("Yamaha")]
    for v in vehiculos:                     # polimorfismo
        print(v.describir(), "-", v.arrancar())
    print(isinstance(vehiculos[0], Vehiculo))   # True
    print(isinstance(vehiculos[0], Moto))       # False

if __name__ == "__main__":
    main()
