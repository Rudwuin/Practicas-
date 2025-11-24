import tkinter as tk
from tkinter import *
from tkinter import ttk, messagebox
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

def formulario_actualizar():
    global tbid, tbarticulo, tbmarca, tbmodelo, tbcantidad, combo, gb, base
    try:
        #Ventana
        base = Tk()
        base.geometry("1280x900")
        base.title("ITStockManager")
        base.configure(bg="#e9eef9") 

        #Barra
        barra = Frame(base, bg="#bfbfbf", height=36)
        barra.pack(side="top", fill="x")
        Label(barra, text="ITStockManager", bg="#bfbfbf", fg="#0f172a",
              font=("Arial", 10, "bold")).pack(side="left", padx=10)

        #Contenido
        contenido = Frame(base, bg="#e9eef9")
        contenido.pack(fill="both", expand=True, padx=40, pady=20)

        #Titulo
        Label(contenido, text="Actualizar artículo",
              font=("Segoe UI", 24, "bold"), bg="#e9eef9", fg="#2146d7")\
            .grid(row=0, column=0, sticky="w")

        Label(contenido, text="Modifique la información del artículo",
              font=("Segoe UI", 14, "bold"), bg="#e9eef9", fg="#0f0f0f")\
            .grid(row=1, column=0, sticky="w", pady=(4, 20))

        #GB
        gb = Frame(contenido, bg="#e9eef9")
        gb.grid(row=2, column=0, sticky="w")
        gb.grid_columnconfigure(0, weight=1)

        #Estilos
        entry_opts = dict(width=42, font=("Arial", 12),
                          bg="#e7d236", relief="flat")
        pad_entry = dict(sticky="w", pady=8, ipady=7)

        #Para buscara mediante el id
        lbid = Label(gb, text="Id", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbid.grid(row=0, column=0, sticky="w", pady=(0,4))
        fila_busqueda = Frame(gb, bg="#e9eef9")
        fila_busqueda.grid(row=1, column=0, sticky="w")

        tbid = Entry(fila_busqueda, **entry_opts)
        tbid.grid(row=0, column=0, sticky="w")
        Button(fila_busqueda, text="Buscar", bg="#2146d7", fg="white",
               font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2",
               command=buscar_articulo)\
            .grid(row=0, column=1, padx=10)

        #Etiquetas
        lbarticulo = Label(gb, text="Artículo", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbarticulo.grid(row=2, column=0, sticky="w", pady=(10,4))
        tbarticulo = Entry(gb, **entry_opts)
        tbarticulo.grid(row=3, column=0, **pad_entry)

        lbmarca = Label(gb, text="Marca", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbmarca.grid(row=4, column=0, sticky="w", pady=(0,4))
        tbmarca = Entry(gb, **entry_opts)
        tbmarca.grid(row=5, column=0, **pad_entry)

        lbmodelo = Label(gb, text="Modelo", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbmodelo.grid(row=6, column=0, sticky="w", pady=(0,4))
        tbmodelo = Entry(gb, **entry_opts)
        tbmodelo.grid(row=7, column=0, **pad_entry)

        lbcantidad = Label(gb, text="Cantidad", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbcantidad.grid(row=8, column=0, sticky="w", pady=(0,4))
        tbcantidad = Entry(gb, **entry_opts)
        tbcantidad.grid(row=9, column=0, **pad_entry)

        lbalmacen = Label(gb, text="Almacén", width=0, font=("Segoe UI", 14, "bold"), bg="#e9eef9")
        lbalmacen.grid(row=10, column=0, sticky="w", pady=(0,4))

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
        acciones.grid(row=13, column=0, sticky="w", pady=(10, 0))
        Button(acciones, text="Actualizar inventario",
               bg="#2146d7", fg="white",
               font=("Segoe UI", 12, "bold"), relief="flat", width=22,
               cursor="hand2", command=actualizar_articulo)\
            .grid(row=0, column=0, padx=(0, 8))

        bloquear_campos()

        #Centrar ventana
        base.update_idletasks()
        w, h = base.winfo_width(), base.winfo_height()
        x = (base.winfo_screenwidth() // 2) - (w // 2)
        y = (base.winfo_screenheight() // 2) - (h // 2)
        base.geometry(f"+{x}+{y}")

        base.mainloop()

    except Exception as error:
        print("Error al mostrar la interfaz, error: {}".format(error))

def bloquear_campos():
    for e in [tbarticulo, tbmarca, tbmodelo, tbcantidad]:
        e.config(state="disabled")
    combo.config(state="disabled")

def desbloquear_campos():
    for e in [tbarticulo, tbmarca, tbmodelo, tbcantidad]:
        e.config(state="normal")
    combo.config(state="readonly")

def buscar_articulo():
    try:
        id_txt = tbid.get().strip()
        if not id_txt.isdigit():
            messagebox.showwarning("ITStockManager", "Ingresa un ID válido (número).")
            return

        cn = CConexion.conexion()
        cur = cn.cursor()
        cur.execute("""SELECT articulo, marca, modelo, cantidad, ubicacion 
                       FROM inventario WHERE id=%s""", (id_txt,))
        fila = cur.fetchone()
        cur.close()
        cn.close()

        if not fila:
            messagebox.showinfo("ITStockManager", "No se encontró un artículo con ese ID.")
            bloquear_campos()
            for e in [tbarticulo, tbmarca, tbmodelo, tbcantidad]:
                e.config(state="normal"); e.delete(0, END); e.config(state="disabled")
            combo.config(state="readonly"); combo.set(""); combo.config(state="disabled")
            return

        #Aqui rellenaria los datos en caso de si estar el id que se ponga
        art, mar, mod, cant, ubi = fila
        desbloquear_campos()
        tbarticulo.delete(0, END); tbarticulo.insert(0, art or "")
        tbmarca.delete(0, END);    tbmarca.insert(0, mar or "")
        tbmodelo.delete(0, END);   tbmodelo.insert(0, mod or "")
        tbcantidad.delete(0, END); tbcantidad.insert(0, str(cant) if cant is not None else "")
        combo.set(ubi or "Sistemas It Tecamac")

    except Exception as e:
        messagebox.showerror("ITStockManager", f"Error al buscar: {e}")

def actualizar_articulo():
    try:
        id_txt = tbid.get().strip()
        if not id_txt.isdigit():
            messagebox.showwarning("ITStockManager", "Primero busca un ID válido.")
            return

        art = tbarticulo.get().strip()
        mar = tbmarca.get().strip()
        mod = tbmodelo.get().strip()
        cant_txt = tbcantidad.get().strip()
        ubi = combo.get().strip()

        if not art or not mar or not mod or not cant_txt:
            messagebox.showwarning("ITStockManager", "Completa todos los campos para actualizar.")
            return
        if not cant_txt.isdigit():
            messagebox.showwarning("ITStockManager", "Cantidad debe ser un número entero.")
            return

        cant = int(cant_txt)

        cn = CConexion.conexion()
        cur = cn.cursor()
        cur.execute("""UPDATE inventario
                       SET articulo=%s, marca=%s, modelo=%s, cantidad=%s, ubicacion=%s
                       WHERE id=%s""",
                    (art, mar, mod, cant, ubi, id_txt))
        cn.commit()
        cur.close()
        cn.close()

        messagebox.showinfo("ITStockManager", "Artículo actualizado correctamente.")

    except Exception as e:
        messagebox.showerror("ITStockManager", f"Error al actualizar: {e}")
