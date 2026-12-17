
import math

# Configuracion del problema
h = 0.2
t_inicial = 0
t_final = 1
y_inicial = 1

# Solucion exacta
def solucion_exacta(t):
    return math.exp(-2 * t)

# Funcion de la ecuacion diferencial
def derivada(t, y):
    return -2 * y

# Metodo numerico de Euler
def metodo_euler():
    y = y_inicial
    pasos = int((t_final - t_inicial) / h)

    print("\nRESULTADOS DEL METODO DE EULER")
    print("-" * 55)
    print(f"{'Tiempo':<12}{'Exacta':<15}{'Euler':<15}{'Error':<10}")
    print("-" * 55)

    for i in range(pasos + 1):

        t = t_inicial + i * h

        exacta = solucion_exacta(t)
        error = abs(exacta - y)

        print(f"{t:<12.1f}{exacta:<15.5f}{y:<15.5f}{error:<10.5f}")

        if i < pasos:
            y = y + h * derivada(t, y)

    print("-" * 55)


# Programa principal
if __name__ == "__main__":

    print("RESOLUCION DE ECUACIONES DIFERENCIALES")
    print("Ecuacion: dy/dt = -2y")
    print("Condicion inicial: y(0) = 1")
    print("Intervalo: [0, 1]")
    print("Paso: h = 0.2")

    print("\nSolucion analitica:")
    print("y(t) = e^(-2t)")

    metodo_euler()
