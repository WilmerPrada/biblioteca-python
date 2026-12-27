"""
datetime: fechas, horas y diferencias de tiempo.

date (fecha), time (hora), datetime (ambas), timedelta (diferencia).
strftime formatea; strptime analiza texto a fecha.
"""
from datetime import date, datetime, timedelta

def main():
    hoy = date.today()
    ahora = datetime.now()
    print("Hoy:", hoy)                             # 2026-12-27
    print("Ahora:", ahora.strftime("%d/%m/%Y %H:%M"))

    nacimiento = date(1994, 5, 15)
    edad_dias = (hoy - nacimiento).days
    print("Días vividos aprox.:", edad_dias)

    dentro_de_una_semana = hoy + timedelta(days=7)
    print("En una semana:", dentro_de_una_semana)

    # Convertir texto a fecha
    fecha = datetime.strptime("27/12/2026", "%d/%m/%Y")
    print(fecha.date(), fecha.strftime("%A"))      # día de la semana

    # Crear una fecha concreta y sus partes
    navidad = date(2026, 12, 25)
    print(navidad.year, navidad.month, navidad.day)
    print("Días hasta Navidad:", (navidad - hoy).days)

if __name__ == "__main__":
    main()
