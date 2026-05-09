

# f = 1/t
# la frecuencia es = 1/t que este tiempo se le llama periodo
# el periodo es la cantidad de tiempo que se tarda en hacer una accion
# en este caso recorrer el circulo entonces nace de la relacion de velocidad se podria decir
# v = d/t d = 1circulo tiempo que toma en darle la vuelta al circulo
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
import matplotlib.animation as animation
matplotlib.use("TkAgg")

# Parámetros de la onda
A = 1         # Amplitud
k = 2 * np.pi # Número de onda (1 ciclo por metro)
omega = 2 * np.pi  # Frecuencia angular (1 ciclo por segundo)
x = np.linspace(0, 2, 1000)  # Posición en el espacio

# Crear la figura
fig, ax = plt.subplots()
line, = ax.plot(x, A * np.sin(k * x), lw=2)
point, = ax.plot([0], [0], 'ro')  # Punto rojo fijo en x = 1

# Configurar límites
ax.set_xlim(0, 2)
ax.set_ylim(-1.2, 1.2)
ax.set_title(r"Onda viajera: $y(x, t) = \sin(kx - \omega t)$")
ax.set_xlabel("Posición (x)")
ax.set_ylabel("Amplitud")

# Función de actualización para la animación
def update(frame):
    t = frame / 15  # 30 cuadros por segundo
    y = A * np.sin(k * x - omega * t)
    line.set_ydata(y)
    
    # Punto fijo en x = 1
    x_fixed = 1
    y_fixed = A * np.sin(k * x_fixed - omega * t)
    point.set_data([x_fixed], [y_fixed])
    
    return line, point

# Crear animación
ani = animation.FuncAnimation(fig, update, frames=120, interval=1000/30, blit=True)

plt.show()

