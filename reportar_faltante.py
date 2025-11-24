#Librerías
import tkinter as tk
from tkinter import *
from tkinter import ttk, messagebox
from Conexionbd import *

#Ventana
def formulario_reportar():
    try:
        #Considero que despues de 5 es bajo stock
        UMBRAL_BAJO = 5  

        #Ventana
        base = tk.Toplevel() if tk._default_root else tk.Tk()
        base.title("ITStockManager")
        base.geometry("1280x900")
        base.configure(bg="#e9eef9")

        #Barra
        barra = Frame(base, bg="#bfbfbf", height=36)
        barra.pack(side="top", fill="x")
        Label(barra, text="ITStockManager", bg="#bfbfbf", fg="#0f172a",
              font=("Arial", 10, "bold")).pack(side="left", padx=10)

        #Contenido
        contenido = Frame(base, bg="#e9eef9")
        contenido.pack(fill="both", expand=True, padx=28, pady=16)

        #Titulo
        Label(contenido, text="Consultar existencias",font=("Segoe UI", 22, "bold"), bg="#e9eef9", fg="#2146d7")\
              .grid(row=0, column=0, sticky="w", pady=(4, 16))

        #Filtro
        fila_opciones = Frame(contenido, bg="#e9eef9")
        fila_opciones.grid(row=1, column=0, sticky="w", pady=(0, 8))

        solo_bajo_var = IntVar(value=0)
        Checkbutton(
            fila_opciones, text="Solo stock bajo",
            bg="#e9eef9", activebackground="#e9eef9",
            command=lambda: cargar_datos()
        , variable=solo_bajo_var).pack(side="left")

        #Marco de la tabla
        marco_tabla = Frame(contenido, bg="#e9eef9")
        marco_tabla.grid(row=2, column=0, sticky="nsew")

        #Columnas
        columnas = ("id", "articulo", "marca", "modelo", "cantidad", "ubicacion")
        encabezados = ("ID", "ARTICULO", "MARCA", "MODELO", "CANTIDAD", "UBICACIÓN")

        #Treeview
        tabla = ttk.Treeview(marco_tabla, columns=columnas, show="headings", height=18)

        #Encabezados
        for c, t in zip(columnas, encabezados):
            tabla.heading(c, text=t)

        #Anchos y alineación
        tabla.column("id",        width=70,  anchor=CENTER, stretch=False)
        tabla.column("articulo",  width=360, anchor=W)
        tabla.column("marca",     width=160, anchor=W)
        tabla.column("modelo",    width=160, anchor=W)
        tabla.column("cantidad",  width=110, anchor=CENTER, stretch=False)
        tabla.column("ubicacion", width=170, anchor=W)
        tabla.tag_configure("bajo", background="#fde68a", foreground="#7a2e0b")  # amarillo suave

        #Scroll
        scroll_y = ttk.Scrollbar(marco_tabla, orient="vertical",   command=tabla.yview)
        scroll_x = ttk.Scrollbar(marco_tabla, orient="horizontal", command=tabla.xview)
        tabla.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        tabla.grid(   row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x.grid(row=1, column=0, sticky="ew")
        marco_tabla.grid_rowconfigure(0, weight=1)
        marco_tabla.grid_columnconfigure(0, weight=1)

        def cargar_datos():
            tabla.delete(*tabla.get_children())
            try:
                cn = CConexion.conexion()
                cur = cn.cursor()
                cur.execute("""SELECT id, articulo, marca, modelo, cantidad, ubicacion
                               FROM inventario
                               ORDER BY id ASC""")
                filas = cur.fetchall()

                for fila in filas:
                    _id, _art, _mar, _mod, _cant, _ubi = fila
                    es_bajo = (_cant is not None and int(_cant) <= UMBRAL_BAJO)
                    if solo_bajo_var.get() and not es_bajo:
                        continue
                    tags = ("bajo",) if es_bajo else ()
                    tabla.insert("", "end", values=fila, tags=tags)

                cur.close()
                cn.close()
            except Exception as e:
                messagebox.showerror("ITStockManager", f"Error al cargar datos: {e}")
                
        cargar_datos()
        cont_botones = Frame(contenido, bg="#e9eef9")
        cont_botones.grid(row=3, column=0, pady=14, sticky="n")

        def reportar_faltante():
            sel = tabla.selection()
            if not sel:
                messagebox.showwarning("ITStockManager", "Selecciona un artículo para reportar.")
                return
            valores = tabla.item(sel[0], "values")
            _id, _art, _mar, _mod, _cant, _ubi = valores
            messagebox.showinfo(
                "ITStockManager",
                f"Se reportó stock bajo del artículo:\n\n"
                f"ID: {_id}\nArtículo: {_art}\nMarca: {_mar}\nModelo: {_mod}\n"
                f"Cantidad actual: {_cant}\nUbicación: {_ubi}"
            )

        Button(
            cont_botones, text="Reportar faltante",
            bg="#2146d7", fg="white", relief="flat",
            font=("Segoe UI", 10, "bold"), width=16,
            cursor="hand2", command=reportar_faltante
        ).grid(row=0, column=0, padx=(0, 10))

        Button(
            cont_botones, text="Volver al menú",
            bg="#2146d7", fg="white", relief="flat",
            font=("Segoe UI", 10, "bold"), width=16,
            cursor="hand2", command=base.destroy
        ).grid(row=0, column=1)

        #Centrar ventana
        base.update_idletasks()
        w, h = base.winfo_width(), base.winfo_height()
        x = (base.winfo_screenwidth() // 2) - (w // 2)
        y = (base.winfo_screenheight() // 2) - (h // 2)
        base.geometry(f"+{x}+{y}")

    except Exception as error:
        print("Error al mostrar la interfaz, error: {}".format(error))
