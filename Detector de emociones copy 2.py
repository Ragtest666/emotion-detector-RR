import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import threading
import tkinter as tk
import random

# Datos de ejemplo (lista vacía que se rellenará en tiempo real)
datos = []

# Función para actualizar los datos (se ejecuta en un hilo separado)
def actualizar_datos():
    while True:
        # Simular la adquisición de datos en tiempo real (por ejemplo, leer de un sensor)
        # Reemplazar con su código real de adquisición de datos
        dato = random.randint(0, 100)  # Ejemplo de dato aleatorio
        datos.append(dato)

        # Indicarle a la animación que actualice el gráfico
        line_plot.set_ydata(datos)
        plt.pause(0.1)  # Breve pausa para dar tiempo al gráfico de actualizarse

# Función para crear la interfaz gráfica
def crear_interfaz():
    global line_plot  # Declarar la variable como global para que pueda ser modificada

    # Crear la ventana principal
    ventana = tk.Tk()
    ventana.title("Gráfico lineal en tiempo real")

    # Crear el área para el gráfico
    figura, ax = plt.subplots()
    line_plot, = ax.plot([], [], marker="o", color="b")

    # Configurar el gráfico
    ax.set_xlabel("Tiempo")
    ax.set_ylabel("Valor")
    ax.set_ylim(0, 100)  # Ajustar el rango del eje Y según sus necesidades

    # Crear el canvas para mostrar el gráfico dentro de Tkinter
    canvas = tk.Canvas(ventana, width=600, height=400)
    canvas.pack()

    # Función para integrar el gráfico de Matplotlib en Tkinter
    def _draw(frame):
        figura.canvas.draw()
        canvas.image = figura.canvas.tostring_rgb()
        canvas.create_image((0, 0), anchor=tk.NW, image=canvas.image)

    # Iniciar la animación
    animacion = FuncAnimation(figura, _draw, interval=100)  # Actualizar cada 100 milisegundos

    # Botón para iniciar la actualización de datos
    def iniciar_actualizacion():
        boton_iniciar.config(state="disabled")
        boton_detener.config(state="normal")
        hilo_actualizacion = threading.Thread(target=actualizar_datos)
        hilo_actualizacion.daemon = True
        hilo_actualizacion.start()

    # Botón para detener la actualización de datos
    def detener_actualizacion():
        boton_iniciar.config(state="normal")
        boton_detener.config(state="disabled")

    boton_iniciar = tk.Button(ventana, text="Iniciar actualización", command=iniciar_actualizacion)
    boton_iniciar.pack(pady=10)

    boton_detener = tk.Button(ventana, text="Detener actualización", state="disabled", command=detener_actualizacion)
    boton_detener.pack(pady=10)

    ventana.mainloop()

# Iniciar la interfaz gráfica
crear_interfaz()
