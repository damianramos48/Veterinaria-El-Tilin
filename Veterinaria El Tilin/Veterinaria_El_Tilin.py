import tkinter as tk
from tkinter import messagebox
import serial
import threading
import time
import mysql.connector

arduino_port = "COM3"
baud_rate = 9600
arduino = None

def conectar_bd():

    conexion = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="1234",
        database="veterinaria"
    )

    return conexion

def guardar_registro():

    try:

        conexion = conectar_bd()

        cursor = conexion.cursor()

        sql = """
        INSERT INTO mascotas
        (
            nombre,
            tipo,
            dueno,
            temperatura,
            estado
        )
        VALUES
        (%s,%s,%s,%s,%s)
        """

        datos = (
            tbMascota.get(),
            tbTipo.get(),
            tbDueno.get(),
            lbTemp.cget("text"),
            lbEstado.cget("text")
        )

        cursor.execute(sql, datos)

        conexion.commit()

        conexion.close()

        messagebox.showinfo(
            "GUARDADO",
            "Registro almacenado"
        )

    except Exception as e:

        messagebox.showerror(
            "ERROR MYSQL",
            str(e)
        )

def conectar():

    global arduino

    try:

        arduino = serial.Serial(
            arduino_port,
            baud_rate
        )

        time.sleep(2)

        lbConexion.config(
            text="CONECTADO",
            fg="green"
        )

        iniciar_lectura()

    except Exception as e:

        messagebox.showerror(
            "ERROR",
            str(e)
        )

def desconectar():

    global arduino

    if arduino and arduino.is_open:

        arduino.close()

        lbConexion.config(
            text="DESCONECTADO",
            fg="red"
        )

def leer_arduino():

    global arduino

    while arduino and arduino.is_open:

        try:

            data = arduino.readline().decode().strip()

            print(data)

            if "TEMP" in data:

                temperatura = float(
                    data.split(":")[1]
                )

                temperatura = round(
                    temperatura
                )

                lbTemp.config(
                    text=str(temperatura) + " °C"
                )

                if temperatura < 37:

                    lbEstado.config(
                        text="TEMPERATURA BAJA",
                        fg="blue"
                    )

                elif temperatura >= 37 and temperatura <= 39:

                    lbEstado.config(
                        text="TEMPERATURA NORMAL",
                        fg="green"
                    )

                else:

                    lbEstado.config(
                        text="TEMPERATURA ALTA",
                        fg="red"
                    )

        except Exception as e:

            print(e)

            break

def iniciar_lectura():

    hilo = threading.Thread(
        target=leer_arduino
    )

    hilo.daemon = True

    hilo.start()

root = tk.Tk()

root.title(
    "Veterinaria Patitas Felices"
)

root.geometry(
    "600x650"
)

root.config(
    bg="lightblue"
)

labelTitulo = tk.Label(
    root,
    text="CLINICA VETERINARIA",
    font=("Arial", 22, "bold"),
    bg="lightblue",
    fg="darkblue"
)

labelTitulo.pack(
    pady=10
)

labelSub = tk.Label(
    root,
    text="Sistema de Monitoreo de Temperatura",
    font=("Arial", 12),
    bg="lightblue"
)

labelSub.pack()

frame = tk.Frame(
    root,
    bg="white",
    bd=3,
    relief="solid"
)

frame.pack(
    pady=20,
    padx=20,
    fill="both",
    expand=True
)

tk.Label(
    frame,
    text="Nombre Mascota",
    bg="white",
    font=("Arial", 12)
).pack()

tbMascota = tk.Entry(
    frame,
    width=30
)

tbMascota.pack(
    pady=5
)

tk.Label(
    frame,
    text="Tipo Mascota",
    bg="white",
    font=("Arial", 12)
).pack()

tbTipo = tk.Entry(
    frame,
    width=30
)

tbTipo.pack(
    pady=5
)

tk.Label(
    frame,
    text="Nombre Dueño",
    bg="white",
    font=("Arial", 12)
).pack()

tbDueno = tk.Entry(
    frame,
    width=30
)

tbDueno.pack(
    pady=5
)

labelTemp = tk.Label(
    frame,
    text="Temperatura de la Mascota",
    font=("Arial", 16, "bold"),
    bg="white"
)

labelTemp.pack(
    pady=20
)

lbTemp = tk.Label(
    frame,
    text="-- °C",
    font=("Arial", 40, "bold"),
    bg="white",
    fg="red"
)

lbTemp.pack(
    pady=10
)

lbEstado = tk.Label(
    frame,
    text="SIN DATOS",
    font=("Arial", 16, "bold"),
    bg="white",
    fg="black"
)

lbEstado.pack(
    pady=10
)

labelConexion = tk.Label(
    frame,
    text="Estado de Conexion",
    font=("Arial", 12),
    bg="white"
)

labelConexion.pack(
    pady=10
)

lbConexion = tk.Label(
    frame,
    text="DESCONECTADO",
    font=("Arial", 14, "bold"),
    fg="red",
    bg="white"
)

lbConexion.pack()

btnConectar = tk.Button(
    frame,
    text="CONECTAR",
    command=conectar,
    width=20,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold")
)

btnConectar.pack(
    pady=10
)

btnDesconectar = tk.Button(
    frame,
    text="DESCONECTAR",
    command=desconectar,
    width=20,
    bg="red",
    fg="white",
    font=("Arial", 12, "bold")
)

btnDesconectar.pack(
    pady=5
)

btnGuardar = tk.Button(
    frame,
    text="GUARDAR REGISTRO",
    command=guardar_registro,
    width=20,
    bg="blue",
    fg="white",
    font=("Arial", 12, "bold")
)

btnGuardar.pack(
    pady=15
)

labelFooter = tk.Label(
    root,
    text="Veterinaria Patitas Felices © 2026",
    font=("Arial", 10),
    bg="lightblue",
    fg="gray"
)

labelFooter.pack(
    pady=10
)

root.mainloop()