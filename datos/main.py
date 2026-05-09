import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from time import sleep

# Datos originales
t1_orig = np.array([0.010368, 0.019808, 0.028448, 0.036480, 0.044128, 0.051264, 0.058112,
                    0.064704, 0.070976, 0.077024, 0.082848, 0.088512, 0.093984, 0.099328,
                    0.104608, 0.109728])
t2_orig = np.array([0.009344, 0.017920, 0.025984, 0.033536, 0.040768, 0.047616, 0.054144,
                    0.060480, 0.066560, 0.072384, 0.078016, 0.083584, 0.088896, 0.094080,
                    0.099200, 0.104128])
t3_orig = np.array([0.009408, 0.018048, 0.026112, 0.033728, 0.040960, 0.047808, 0.054400,
                    0.060736, 0.066816, 0.072704, 0.078400, 0.083904, 0.089280, 0.094528,
                    0.099584, 0.104576])

# Distancias
y = np.array([0.01 * i for i in range(1, 17)])

# Modelo cuadrático


def modelo(t, y0, v0, g_div2):
    return y0 + v0 * t - g_div2 * t**2


def obtener_g(t, y):
    popt, _ = curve_fit(modelo, t, y)
    return abs(2 * popt[2])


# Valor aceptado
g_aceptado = 9.79908

# Cálculo de factores de escala
g1 = obtener_g(t1_orig, y)
g2 = obtener_g(t2_orig, y)
g3 = obtener_g(t3_orig, y)
alpha1 = np.sqrt(g1 / g_aceptado)
alpha2 = np.sqrt(g2 / g_aceptado)
alpha3 = np.sqrt(g3 / g_aceptado)

# Aplicar escalas
t1_mod = t1_orig * alpha1
t2_mod = t2_orig * alpha2
t3_mod = t3_orig * alpha3

promedio = (t1_mod + t2_mod + t3_mod)/3
hoja = 17
maximo = max(promedio)
for i in range(16):
    print(f"x={round(promedio[i], 5)},    y={
          round((hoja * promedio[i])/0.1600, 2)}cm")
