#Librerias
import tkinter as tk
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

from Agregar import AAgregar
from Conexionbd import *

#Variables Globales
class Inventario:
    global tbid
    tbid = None

    global tbcantidad
    tbcantidad = None

    global tbmarca
    tbmarca = None

    global tbmodelo
    tbmodelo = None

    global tbarticulo
    tbarticulo = None

    global gb
    gb = None

    global combo
    combo = None

    global base
    base = None


def Formulario():
    global tbid, tbcantidad, tbmarca, tbmodelo, tbarticulo, gb, combo, base
    try:
        #Ventana
        base = Tk()
        base.geometry("1280x900")
        base.title("ITStockManager")
        base.configure(bg="#e9eef9")

        #Barra superior
        barra = Frame(base, bg="#bfbfbf", height=36)
        barra.pack(side="top", fill="x")
        Label(barra, text="ITStockManager", bg="#bfbfbf", fg="#0f172a",
              font=("Arial", 10, "bold")).pack(side="left", padx=10)

        #Contenido
        contenido = Frame(base, bg="#e9eef9")
        contenido.pack(anchor="nw", padx=40, pady=20)

        #Título y subtítulo
        Label(contenido, text="Registrar articulo",
              font=("Segoe UI", 24, "bold"), bg="#e9eef9", fg="#2146d7")\
            .grid(row=0, column=0, sticky="w")

        Label(contenido, text="Añada la información del articulo",
              font=("Segoe UI", 14, "bold"), bg="#e9eef9", fg="#0f0f0f")\
            .grid(row=1, column=0, sticky="w", pady=(4, 20))

        gb = Frame(contenido, bg="#e9eef9")
        gb.grid(row=2, column=0, sticky="w")
        gb.grid_columnconfigure(0, weight=1)       

        #Estilos de entradas
        entry_opts = dict(width=42, font=("Arial", 12),
                          bg="#e7d236", 
                          relief="flat")
        pad_label = dict(sticky="w", pady=8)
        pad_entry = dict(sticky="w", pady=8, ipady=7)

        #Etiquetas
        lbid = Label(gb, text="Id", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbid.grid(row=0, column=0, sticky="w", pady=(0, 4))
        tbid = Entry(gb, **entry_opts)
        tbid.grid(row=1, column=0, **pad_entry)
        tbid.insert(0, "Se genera automaticamente")
        tbid.configure(state="disable",disabledbackground="#e7d236",disabledforeground="#000000",cursor="arrow")

        lbarticulo = Label(gb, text="Articulo", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbarticulo.grid(row=2, column=0, sticky="w", pady=(0, 4))
        tbarticulo = Entry(gb, **entry_opts)
        tbarticulo.grid(row=3, column=0, **pad_entry)

        lbmarca = Label(gb, text="Marca", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbmarca.grid(row=4, column=0, sticky="w", pady=(0, 4))
        tbmarca = Entry(gb, **entry_opts)
        tbmarca.grid(row=5, column=0, **pad_entry)

        lbmodelo = Label(gb, text="Modelo", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbmodelo.grid(row=6, column=0, sticky="w", pady=(0, 4))
        tbmodelo = Entry(gb, **entry_opts)
        tbmodelo.grid(row=7, column=0, **pad_entry)

        lbcantidad = Label(gb, text="Cantidad", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbcantidad.grid(row=8, column=0, sticky="w", pady=(0, 4))
        tbcantidad = Entry(gb, **entry_opts)
        tbcantidad.grid(row=9, column=0, **pad_entry)

        lbalmacen = Label(gb, text="Almacén", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbalmacen.grid(row=10, column=0, sticky="w", pady=(0, 4))

        opcion = tk.StringVar(value="Sistemas It Tecamac")

        estilo = ttk.Style()
        estilo.theme_use(estilo.theme_use())
        estilo.configure("Amarillo.TCombobox",
                         fieldbackground="#e7d236",
                         background="#e7d236")

        combo = ttk.Combobox(gb, values=["Sistemas It Tecamac"],
                             textvariable=opcion, state="readonly",
                             width=39, style="Amarillo.TCombobox")
        combo.grid(row=11, column=0, **pad_entry)

        #Boton 
        acciones = Frame(gb, bg="#e9eef9")
        acciones.grid(row=12, column=0, pady=(6, 0))   
        btn = Button(acciones, text="Registrar artículo",
                     bg="#2146d7", fg="white",
                     font=("Segoe UI", 12, "bold"),
                     relief="flat", width=18, cursor="hand2",
                     command=agregararticulo)
        btn.grid(row=0, column=0, padx=(0, 8))

        #Centrarventana 
        base.update_idletasks()
        w, h = base.winfo_width(), base.winfo_height()
        x = (base.winfo_screenwidth() // 2) - (w // 2)
        y = (base.winfo_screenheight() // 2) - (h // 2)
        base.geometry(f"+{x}+{y}")

        base.mainloop()

    except Exception as error:
        print("Error al mostrar la interfaz, error: {}".format(error))


def agregararticulo():
    global tbarticulo, tbmodelo, tbcantidad, tbmarca, combo, gb
    try:
        if tbarticulo is None or tbcantidad is None or tbmodelo is None or tbmarca is None or combo is None:
            print("Los Widgets no estan inicializados")
            return

        articulo = tbarticulo.get()
        modelo = tbmodelo.get()
        cantidad = tbcantidad.get()
        marca = tbmarca.get()
        ubicacion = combo.get()

        AAgregar().Agregar_Articulos(articulo, marca, modelo, cantidad, ubicacion)

        messagebox.showinfo("ITStockManager", "Los datos fueron guardados")

        tbarticulo.delete(0, END)
        tbmodelo.delete(0, END)
        tbcantidad.delete(0, END)
        tbmarca.delete(0, END)

    except ValueError as error:
        print("Error al ingresar los datos {}".format(error))

