#Librerías
import tkinter as tk
from tkinter import *
from tkinter import ttk, messagebox
from Conexionbd import *

#Ventana
def formulario_solicitudes():
    try:
        #Ventana
        base = tk.Toplevel() if tk._default_root else tk.Tk()
        base.title("ITStockManager")
        base.geometry("1600x900")
        base.configure(bg="#e9eef9")

        #Barra
        barra = Frame(base, bg="#bfbfbf", height=36)
        barra.pack(side="top", fill="x")
        Label(barra, text="ITStockManager", bg="#bfbfbf", fg="#0f172a",
              font=("Arial", 10, "bold")).pack(side="left", padx=10)

        #Contenido
        contenido = Frame(base, bg="#e9eef9")
        contenido.pack(fill="both", expand=True, padx=28, pady=16)

        #Título
        Label(contenido, text="Solicitudes de salida (pendientes)",
              font=("Segoe UI", 22, "bold"), bg="#e9eef9", fg="#2146d7")\
            .grid(row=0, column=0, sticky="w", pady=(4, 16))

        #Marco principal: tabla a la izquierda, detalle a la derecha
        marco = Frame(contenido, bg="#e9eef9")
        marco.grid(row=1, column=0, sticky="nsew")
        contenido.grid_rowconfigure(1, weight=1)
        contenido.grid_columnconfigure(0, weight=1)

        #Tabla
        marco_tabla = Frame(marco, bg="#e9eef9")
        marco_tabla.grid(row=0, column=0, sticky="nsew", padx=(0,16))
        marco.grid_rowconfigure(0, weight=1)
        marco.grid_columnconfigure(0, weight=3)

        columnas = ( "folio", "fecha", "estado", "id_art", "articulo", "marca","modelo", "cantidad", "destino", "motivo", "solicitante")
        encabezados = ("Folio", "Fecha", "Estado", "ID Art.", "Artículo", "Marca","Modelo", "Cantidad", "Destino", "Motivo", "Solicitante" )

        tabla = ttk.Treeview(marco_tabla, columns=columnas, show="headings", height=18)
        for c, t in zip(columnas, encabezados):
            tabla.heading(c, text=t)

        #Anchos
        tabla.column("folio",       width=120, anchor=W)
        tabla.column("fecha",       width=150, anchor=W)
        tabla.column("estado",      width=100, anchor=CENTER, stretch=False)
        tabla.column("id_art",      width=70,  anchor=CENTER, stretch=False)
        tabla.column("articulo",    width=260, anchor=W)
        tabla.column("marca",       width=140, anchor=W)
        tabla.column("modelo",      width=140, anchor=W)
        tabla.column("cantidad",    width=100, anchor=CENTER, stretch=False)
        tabla.column("destino",     width=160, anchor=W)
        tabla.column("motivo",      width=180, anchor=W)
        tabla.column("solicitante", width=180, anchor=W)

        scroll_y = ttk.Scrollbar(marco_tabla, orient="vertical",   command=tabla.yview)
        scroll_x = ttk.Scrollbar(marco_tabla, orient="horizontal", command=tabla.xview)
        tabla.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        tabla.grid(   row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x.grid(row=1, column=0, sticky="ew")
        marco_tabla.grid_rowconfigure(0, weight=1)
        marco_tabla.grid_columnconfigure(0, weight=1)

        #Panel de detalle 
        detalle = Frame(marco, bg="#e9eef9")
        detalle.grid(row=0, column=1, sticky="nsew")
        marco.grid_columnconfigure(1, weight=3)

        Label(detalle, text="Detalle", font=("Segoe UI", 14, "bold"),
              bg="#e9eef9", fg="#0f172a").pack(anchor="w")

        txt_detalle = Text(detalle, width=50, height=20, bg="#f8fafc", relief="flat")
        txt_detalle.pack(fill="both", expand=True, pady=(8, 8))

        #Donde se ponen los botones
        cont_botones = Frame(contenido, bg="#e9eef9")
        cont_botones.grid(row=2, column=0, pady=14, sticky="w")

        def limpiar_detalle():
            txt_detalle.config(state="normal")
            txt_detalle.delete("1.0", END)
            txt_detalle.config(state="disabled")

        def mostrar_detalle():
            sel = tabla.selection()
            if not sel:
                limpiar_detalle()
                return
            vals = tabla.item(sel[0], "values")
            (folio, fecha, estado, id_art, art, mar, mod,
             cant, dest, mot, solic) = vals
            info = (
                f"Folio: {folio}\n"
                f"Fecha: {fecha}\n"
                f"Estado: {estado}\n\n"
                f"Artículo: {art} (ID {id_art})\n"
                f"Marca/Modelo: {mar} / {mod}\n"
                f"Cantidad: {cant}\n"
                f"Destino: {dest}\n"
                f"Motivo: {mot}\n"
                f"Solicitante: {solic}\n"
            )
            txt_detalle.config(state="normal")
            txt_detalle.delete("1.0", END)
            txt_detalle.insert("1.0", info)
            txt_detalle.config(state="disabled")

        tabla.bind("<<TreeviewSelect>>", lambda e: mostrar_detalle())

        def cargar_datos():
            tabla.delete(*tabla.get_children())
            limpiar_detalle()
            try:
                cn = CConexion.conexion()
                cur = cn.cursor()
                # Solo pendientes
                sql = """ SELECT  s.folio, DATE_FORMAT(s.fecha, '%Y-%m-%d %H:%i') AS fecha,s.estado,
                      i.id AS id_articulo, i.articulo, i.marca, i.modelo,s.cantidad, d.nombre AS destino,m.nombre AS motivo,
                      s.solicitante, s.id_solicitud FROM solicitudes_salida s JOIN inventario i   ON i.id = s.id_articulo
                      JOIN destinos d     ON d.id_destino = s.id_destino JOIN motivos_salida m ON m.id_motivo = s.id_motivo
                      WHERE s.estado = 'pendiente' ORDER BY s.fecha DESC """
                cur.execute(sql)
                filas = cur.fetchall()
                for f in filas:
                    tabla.insert("", "end", values=f[:-1], tags=(f[-1],)) 
                cur.close(); cn.close()
            except Exception as e:
                messagebox.showerror("ITStockManager", f"Error al cargar datos: {e}")

        cargar_datos()

        def obtener_seleccion():
            sel = tabla.selection()
            if not sel:
                messagebox.showwarning("ITStockManager", "Selecciona una solicitud.")
                return None
            vals = tabla.item(sel[0], "values")
            id_solicitud = tabla.item(sel[0], "tags")[0]
            return id_solicitud, vals

        def aprobar():
            data = obtener_seleccion()
            if not data:
                return
            id_solicitud, vals = data
            (folio, fecha, estado, id_art, art, mar, mod,
             cant, dest, mot, solic) = vals
            cant = int(cant)

            try:
                cn = CConexion.conexion()
                cur = cn.cursor()
                cur.execute("SELECT cantidad FROM inventario WHERE id=%s", (id_art,))
                row = cur.fetchone()
                if not row:
                    raise Exception("Artículo no encontrado en inventario.")
                stock = int(row[0] or 0)
                if stock < cant:
                    messagebox.showwarning(
                        "ITStockManager",
                        f"No hay stock suficiente.\nSolicitado: {cant} | Disponible: {stock}"
                    )
                    cur.close(); cn.close()
                    return

                cur.execute("UPDATE inventario SET cantidad = cantidad - %s WHERE id = %s",
                            (cant, id_art))
                cur.execute("UPDATE solicitudes_salida SET estado='aprobada', fecha=NOW() "
                            "WHERE id_solicitud=%s", (id_solicitud,))
                cn.commit()
                cur.close(); cn.close()

                messagebox.showinfo("ITStockManager",
                    f"Solicitud {folio} aprobada.\nSe descontaron {cant} pza(s) del inventario.")
                cargar_datos()

            except Exception as e:
                messagebox.showerror("ITStockManager", f"Error al aprobar: {e}")

        def rechazar():
            data = obtener_seleccion()
            if not data:
                return
            id_solicitud, vals = data
            folio = vals[0]
            try:
                cn = CConexion.conexion()
                cur = cn.cursor()
                cur.execute("UPDATE solicitudes_salida SET estado='rechazada', fecha=NOW() "
                            "WHERE id_solicitud=%s", (id_solicitud,))
                cn.commit()
                cur.close(); cn.close()
                messagebox.showinfo("ITStockManager", f"Solicitud {folio} rechazada.")
                cargar_datos()
            except Exception as e:
                messagebox.showerror("ITStockManager", f"Error al rechazar: {e}")
         
        #Botones 
        Button(cont_botones, text="Aprobar", bg="#2146d7", fg="white",
               relief="flat", font=("Segoe UI", 10, "bold"),
               width=16, cursor="hand2", command=aprobar)\
            .grid(row=0, column=0, padx=(0,10))

        Button(cont_botones, text="Rechazar", bg="#2146d7", fg="white",
               relief="flat", font=("Segoe UI", 10, "bold"),
               width=16, cursor="hand2", command=rechazar)\
            .grid(row=0, column=1, padx=(0,10))

        Button(cont_botones, text="Volver al menú", bg="#2146d7", fg="white",
               relief="flat", font=("Segoe UI", 10, "bold"),
               width=16, cursor="hand2", command=base.destroy)\
            .grid(row=0, column=2)

        #Centrar
        base.update_idletasks()
        w, h = base.winfo_width(), base.winfo_height()
        x = (base.winfo_screenwidth() // 2) - (w // 2)
        y = (base.winfo_screenheight() // 2) - (h // 2)
        base.geometry(f"+{x}+{y}")

    except Exception as error:
        print("Error al mostrar la interfaz, error: {}".format(error))
