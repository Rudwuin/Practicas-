#Librerías 
import tkinter as tk
from tkinter import *
from tkinter import ttk, messagebox
from Conexionbd import *


class SolicitudSalida:
    global tbid_articulo, tbcantidad, cb_destino, cb_motivo, tb_solicitante
    global base, gb, lbl_info_articulo

    tbid_articulo = None
    tbcantidad = None
    cb_destino = None
    cb_motivo = None
    tb_solicitante = None
    lbl_info_articulo = None
    base = None
    gb = None


def cargar_catalogo(query): 
    cn = CConexion.conexion()
    cur = cn.cursor()
    cur.execute(query)
    filas = cur.fetchall()
    cur.close()
    cn.close()
    return filas


def generar_folio_con_id(id_solicitud, cur, cn):
    cur.execute(""" UPDATE solicitudes_salida SET folio = CONCAT('SLD-', LPAD(%s, 6, '0'))
        WHERE id_solicitud = %s """, (id_solicitud, id_solicitud))
    cn.commit()


def insertar_solicitud(id_articulo, cantidad, id_destino, id_motivo, solicitante):
    cn = CConexion.conexion()
    cur = cn.cursor()
    cur.execute(""" INSERT INTO solicitudes_salida (folio, id_articulo, cantidad, id_destino, id_motivo, solicitante, estado)
        VALUES (NULL, %s, %s, %s, %s, %s, 'pendiente') """, (id_articulo, cantidad, id_destino, id_motivo, solicitante))
    cn.commit()

    id_sol = cur.lastrowid
    generar_folio_con_id(id_sol, cur, cn)

    cur.close()
    cn.close()
    return id_sol

def obtener_info(id_articulo):
    cn = CConexion.conexion()
    cur = cn.cursor()
    cur.execute(""" SELECT articulo, marca, modelo FROM inventario WHERE id = %s""", (id_articulo,))
    fila = cur.fetchone()
    cur.close()
    cn.close()
    return fila

def formulario_salida():
    global tbid_articulo, tbcantidad, cb_destino, cb_motivo, tb_solicitante, base, gb, lbl_info_articulo

    try:
        # Ventana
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
        contenido.pack(anchor="nw", padx=40, pady=20, fill="both")

        #Título
        Label(contenido, text="Editar reporte",
              font=("Segoe UI", 24, "bold"), bg="#e9eef9", fg="#2146d7")\
            .grid(row=0, column=0, sticky="w")

        Label(contenido, text="Modifique los siguientes campos para completar su solicitud.",
              font=("Segoe UI", 14, "bold"), bg="#e9eef9", fg="#0f0f0f")\
            .grid(row=1, column=0, sticky="w", pady=(4, 18))

        #GB
        gb = Frame(contenido, bg="#e9eef9")
        gb.grid(row=2, column=0, sticky="w")
        gb.grid_columnconfigure(0, weight=1)

        #Estilos
        entry_opts = dict(width=42, font=("Arial", 12),
                          bg="#e7d236", relief="flat")
        pad_entry = dict(sticky="w", pady=8, ipady=6)

        #Etiquetas
        Label(gb, text="Tipo de material (ID de artículo)", width=0,
              font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=0, column=0, sticky="w", pady=(0, 4))
        tbid_articulo = Entry(gb, **entry_opts)
        tbid_articulo.grid(row=1, column=0, **pad_entry)

        # Info dinámica del artículo
        lbl_info_articulo = Label(gb, text="", font=("Segoe UI", 10), bg="#e9eef9", fg="#0f172a")
        lbl_info_articulo.grid(row=2, column=0, sticky="w", pady=(0, 8))

        #Cantidad
        Label(gb, text="Cantidad", width=0,font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=3, column=0, sticky="w", pady=(0, 4))
        tbcantidad = Entry(gb, **entry_opts)
        tbcantidad.insert(0, "1")
        tbcantidad.grid(row=4, column=0, **pad_entry)

        #Destino
        Label(gb, text="Destino", width=0,font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=5, column=0, sticky="w", pady=(0, 4))
        destinos = cargar_catalogo("SELECT id_destino, nombre FROM destinos ORDER BY nombre ASC")
        var_destino = tk.StringVar()
        cb_destino = ttk.Combobox(gb, textvariable=var_destino, width=39, state="readonly")
        cb_destino["values"] = [f"{d[0]} - {d[1]}" for d in destinos]
        cb_destino.grid(row=6, column=0, **pad_entry)

        #Motivo
        Label(gb, text="Motivo de la solicitud", width=0,font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=7, column=0, sticky="w", pady=(0, 4))
        motivos = cargar_catalogo("SELECT id_motivo, nombre FROM motivos_salida ORDER BY nombre ASC")
        var_motivo = tk.StringVar()
        cb_motivo = ttk.Combobox(gb, textvariable=var_motivo, width=39, state="readonly")
        cb_motivo["values"] = [f"{m[0]} - {m[1]}" for m in motivos]
        cb_motivo.grid(row=8, column=0, **pad_entry)

        #Solicitante
        Label(gb, text="¿Quién solicita?", width=0,
              font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=9, column=0, sticky="w", pady=(0, 4))
        tb_solicitante = Entry(gb, **entry_opts)
        tb_solicitante.insert(0, "Ing. Rudwuin Centeno")
        tb_solicitante.grid(row=10, column=0, **pad_entry)

        def ver_articulo(_evt=None):
            txt = tbid_articulo.get().strip()
            if not txt.isdigit():
                lbl_info_articulo.config(text="ID inválido.")
                return
            info = obtener_info(int(txt))
            if info:
                art, mar, mod = info
                lbl_info_articulo.config(
                    text=f"Artículo: {art} | Marca: {mar} | Modelo: {mod}"
                )
            else:
                lbl_info_articulo.config(text="Artículo no encontrado.")

        tbid_articulo.bind("<FocusOut>", ver_articulo)
        tbid_articulo.bind("<Return>", ver_articulo)

        #Boton
        acciones = Frame(gb, bg="#e9eef9")
        acciones.grid(row=12, column=0, sticky="w", pady=(16, 0))
        Button(acciones, text="Enviar reporte", bg="#2146d7", fg="white", relief="flat",font=("Segoe UI", 12, "bold"), width=18, cursor="hand2",
               command=lambda: enviar()).grid(row=0, column=0)
        
        def enviar():
            try:  
                id_txt = tbid_articulo.get().strip()
                if not id_txt.isdigit():
                    messagebox.showwarning("ITStockManager", "Ingresa un ID de artículo válido.")
                    return
                cant_txt = tbcantidad.get().strip()
                if not cant_txt.isdigit() or int(cant_txt) <= 0:
                    messagebox.showwarning("ITStockManager", "Ingresa una cantidad válida (>0).")
                    return
                if not cb_destino.get():
                    messagebox.showwarning("ITStockManager", "Selecciona un destino.")
                    return
                if not cb_motivo.get():
                    messagebox.showwarning("ITStockManager", "Selecciona un motivo.")
                    return

                #Combobox separarlos
                id_destino = int(cb_destino.get().split(" - ", 1)[0])
                id_motivo  = int(cb_motivo.get().split(" - ", 1)[0])

                id_art = int(id_txt)
                cant   = int(cant_txt)
                solicit = tb_solicitante.get().strip() or "Sin nombre"

                #Insert
                id_sol = insertar_solicitud(id_art, cant, id_destino, id_motivo, solicit)

                messagebox.showinfo("ITStockManager",
                    f"Solicitud enviada.\nFolio generado: SLD-{str(id_sol).zfill(6)}")
                tbcantidad.delete(0, END); tbcantidad.insert(0, "1")
            except Exception as e:
                messagebox.showerror("ITStockManager", f"Error al enviar: {e}")

        #Centrar
        base.update_idletasks()
        w, h = base.winfo_width(), base.winfo_height()
        x = (base.winfo_screenwidth() // 2) - (w // 2)
        y = (base.winfo_screenheight() // 2) - (h // 2)
        base.geometry(f"+{x}+{y}")

        base.mainloop()

    except Exception as error:
        print("Error al mostrar la interfaz, error: {}".format(error))



