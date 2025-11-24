# Librerias
import tkinter as tk
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

from Agregar import AAgregar
from Conexionbd import *

# Variables Globales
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

#Funcion para buscar
def buscar_articuloid(event=None):
    global tbid, tbarticulo, tbmarca, tbmodelo, tbcantidad, combo
    try:
        id_txt = tbid.get().strip()
        if not id_txt.isdigit():
            messagebox.showwarning("ITStockManager", "Ingresa un ID válido (número).")
            return

        id_int = int(id_txt)

        cn = CConexion.conexion()
        cur = cn.cursor()
        cur.execute("SELECT articulo, marca, modelo, cantidad, ubicacion FROM inventario WHERE id=%s", (id_int,))
        fila = cur.fetchone()

        for campo in [tbarticulo, tbmarca, tbmodelo, tbcantidad]:
            campo.config(state="normal")
            campo.delete(0, END)
        if fila:
            articulo, marca, modelo, cantidad, ubicacion = fila
            tbarticulo.insert(0, articulo)
            tbmarca.insert(0, marca)
            tbmodelo.insert(0, modelo)
            tbcantidad.insert(0, cantidad)
            #combo
            try:
                combo.configure(state="normal")
                combo.set(ubicacion if ubicacion else "")
                combo.configure(state="disabled")
            except:
                pass

            #bloquear para que no se editen
            for campo in [tbarticulo, tbmarca, tbmodelo, tbcantidad]:
                campo.config(state="readonly")
        else:
            messagebox.showinfo("ITStockManager", f"No existe un artículo con ID {id_int}.")
            for campo in [tbarticulo, tbmarca, tbmodelo, tbcantidad]:
                campo.config(state="readonly")
            try:
                combo.configure(state="normal")
                combo.set("")
                combo.configure(state="disabled")
            except:
                pass

        cur.close(); cn.close()

    except Exception as e:
        messagebox.showerror("ITStockManager", f"Error al buscar: {e}")


#Elminar articulos
def eliminar_articulo():
    global tbid, tbarticulo, tbmarca, tbmodelo, tbcantidad, combo
    try:
        id_txt = tbid.get().strip()
        if not id_txt.isdigit():
            messagebox.showwarning("ITStockManager", "Ingresa un ID válido (número).")
            return
        id_int = int(id_txt)

        #Mostrar los datos
        articulo = tbarticulo.get()
        marca = tbmarca.get()
        modelo = tbmodelo.get()
        cantidad = tbcantidad.get()
        ubicacion = ""
        try:
            ubicacion = combo.get()
        except:
            pass

        ok = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Eliminar el artículo?\n\n"
            f"ID: {id_int}\n"
            f"Artículo: {articulo}\n"
            f"Marca: {marca}\n"
            f"Modelo: {modelo}\n"
            f"Cantidad: {cantidad}\n"
            f"Ubicación: {ubicacion}\n"
        )
        if not ok:
            return

        cn = CConexion.conexion()
        cur = cn.cursor()
        cur.execute("DELETE FROM inventario WHERE id=%s", (id_int,))
        cn.commit()
        cur.close(); cn.close()

        #Limpiar mi formulario
        for campo in [tbid, tbarticulo, tbmarca, tbmodelo, tbcantidad]:
            campo.config(state="normal")
            campo.delete(0, END)
        try:
            combo.configure(state="normal")
            combo.set("")
            combo.configure(state="disabled")
        except:
            pass

        messagebox.showinfo("ITStockManager", "Artículo eliminado correctamente.")

    except Exception as e:
        messagebox.showerror("ITStockManager", f"Error al eliminar: {e}")


def Formulario_eliminar():
    global tbid, tbcantidad, tbmarca, tbmodelo, tbarticulo, gb, combo, base
    try:
        # Ventana
        base = Tk()
        base.geometry("1280x900")
        base.title("ITStockManager")
        base.configure(bg="#e9eef9")

        # Barra superior
        barra = Frame(base, bg="#bfbfbf", height=36)
        barra.pack(side="top", fill="x")
        Label(barra, text="ITStockManager", bg="#bfbfbf", fg="#0f172a",
              font=("Arial", 10, "bold")).pack(side="left", padx=10)

        # Contenido
        contenido = Frame(base, bg="#e9eef9")
        contenido.pack(anchor="nw", padx=40, pady=20)

        # Título y subtítulo
        Label(contenido, text="Eliminar articulo",
              font=("Segoe UI", 24, "bold"), bg="#e9eef9", fg="#2146d7")\
            .grid(row=0, column=0, sticky="w")

        Label(contenido, text="Añada el ID del articulo que desea eliminar",
              font=("Segoe UI", 14, "bold"), bg="#e9eef9", fg="#0f0f0f")\
            .grid(row=1, column=0, sticky="w", pady=(4, 20))

        gb = Frame(contenido, bg="#e9eef9")
        gb.grid(row=2, column=0, sticky="w")
        gb.grid_columnconfigure(0, weight=1)

        # Estilos de entradas
        entry_opts = dict(width=42, font=("Arial", 12),
                          bg="#e7d236",
                          relief="flat",disabledbackground="#e7d236",disabledforeground="#000000")
        pad_entry = dict(sticky="w", pady=8, ipady=7)

        # Etiquetas
        lbid = Label(gb, text="Id", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbid.grid(row=0, column=0, sticky="w", pady=(0, 4))
        tbid = Entry(gb, **entry_opts)
        tbid.grid(row=1, column=0, **pad_entry)
        #Para que funcione el Enter
        tbid.bind("<Return>", buscar_articuloid)      

        lbarticulo = Label(gb, text="Articulo", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbarticulo.grid(row=2, column=0, sticky="w", pady=(0, 4))
        tbarticulo = Entry(gb, **entry_opts, state="readonly")
        tbarticulo.grid(row=3, column=0, **pad_entry)

        lbmarca = Label(gb, text="Marca", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbmarca.grid(row=4, column=0, sticky="w", pady=(0, 4))
        tbmarca = Entry(gb, **entry_opts, state="readonly")
        tbmarca.grid(row=5, column=0, **pad_entry)

        lbmodelo = Label(gb, text="Modelo", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbmodelo.grid(row=6, column=0, sticky="w", pady=(0, 4))
        tbmodelo = Entry(gb, **entry_opts, state="readonly")
        tbmodelo.grid(row=7, column=0, **pad_entry)

        lbcantidad = Label(gb, text="Cantidad", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbcantidad.grid(row=8, column=0, sticky="w", pady=(0, 4))
        tbcantidad = Entry(gb, **entry_opts, state="readonly")
        tbcantidad.grid(row=9, column=0, **pad_entry)

        lbalmacen = Label(gb, text="Almacén", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbalmacen.grid(row=10, column=0, sticky="w", pady=(0, 4))

        opcion = tk.StringVar(value="")
        estilo = ttk.Style()
        estilo.theme_use(estilo.theme_use())
        estilo.configure("Amarillo.TCombobox",
                         fieldbackground="#e7d236",
                         background="#e7d236")

        combo = ttk.Combobox(gb, values=[""], textvariable=opcion,
                             state="disabled", width=39, style="Amarillo.TCombobox")
        combo.grid(row=11, column=0, **pad_entry)

        # Boton Eliminar
        acciones = Frame(gb, bg="#e9eef9")
        acciones.grid(row=12, column=0, sticky="w", pady=(18, 0))
        btn = Button(acciones, text="Eliminar artículo",
                     bg="#2146d7", fg="white",
                     font=("Segoe UI", 12, "bold"),
                     relief="flat", width=18, cursor="hand2",
                     command=eliminar_articulo)
        btn.grid(row=0, column=0, padx=(0, 8))

        base.mainloop()

    except Exception as error:
        print("Error al mostrar la interfaz, error: {}".format(error))


