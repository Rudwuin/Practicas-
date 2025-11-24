import tkinter as tk
from tkinter import *
from tkinter import ttk, messagebox
from Conexionbd import CConexion   # Tu clase de conexión


def obtener_kpis_principales():
    total_articulos = 0
    stock_total = 0
    stock_bajo = 0
    solicitudes_hoy = 0
    solicitudes_pendientes = 0
    solicitudes_atendidas = 0

    try:
        cn = CConexion.conexion()
        cur = cn.cursor()

        #Total de artículos
        cur.execute("SELECT COUNT(*) FROM inventario")
        total_articulos = cur.fetchone()[0] or 0

        #Stock total
        cur.execute("SELECT IFNULL(SUM(cantidad), 0) FROM inventario")
        stock_total = cur.fetchone()[0] or 0

        #Artículos con stock bajo
        cur.execute("SELECT COUNT(*) FROM inventario WHERE cantidad <= 3")
        stock_bajo = cur.fetchone()[0] or 0

        #Solicitudes generadas hoy
        cur.execute("SELECT COUNT(*) FROM solicitudes_salida WHERE DATE(fecha) = CURDATE()")
        solicitudes_hoy = cur.fetchone()[0] or 0

        #Solicitudes pendientes
        cur.execute("SELECT COUNT(*) FROM solicitudes_salida WHERE estado = 'pendiente'")
        solicitudes_pendientes = cur.fetchone()[0] or 0

        #Solicitudes atendidas
        cur.execute("SELECT COUNT(*) FROM solicitudes_salida WHERE estado = 'aprobada'")
        solicitudes_atendidas = cur.fetchone()[0] or 0

        cur.close()
        cn.close()
    except Exception as e:
        messagebox.showerror("ITStockManager", f"Error al obtener KPIs: {e}")

    return {
        "total_articulos": total_articulos,
        "stock_total": stock_total,
        "stock_bajo": stock_bajo,
        "solicitudes_hoy": solicitudes_hoy,
        "solicitudes_pendientes": solicitudes_pendientes,
        "solicitudes_atendidas": solicitudes_atendidas,
    }


def obtener_top5_materiales():
    """
    Devuelve una lista de tuplas con:
      (id_articulo, articulo, veces_solicitado)
    Ordenado de mayor a menor.
    """
    filas = []
    try:
        cn = CConexion.conexion()
        cur = cn.cursor()
        sql = """
            SELECT 
                i.id,
                i.articulo,
                COUNT(*) AS veces
            FROM solicitudes_salida s
            JOIN inventario i ON i.id = s.id_articulo
            GROUP BY i.id, i.articulo
            ORDER BY veces DESC
            LIMIT 5
        """
        cur.execute(sql)
        filas = cur.fetchall()
        cur.close()
        cn.close()
    except Exception as e:
        messagebox.showerror("ITStockManager", f"Error al obtener Top 5 materiales: {e}")

    return filas

def Formulario_kpis():
    try:
        #Ventana
        base = tk.Tk()
        base.title("ITStockManager - KPIs Ingeniero")
        base.geometry("1280x720")
        base.configure(bg="#e9eef9")

        #Barrar
        barra = Frame(base, bg="#bfbfbf", height=36)
        barra.pack(side="top", fill="x")
        Label(barra, text="ITStockManager", bg="#bfbfbf", fg="#0f172a",
              font=("Arial", 10, "bold")).pack(side="left", padx=10)

        #Contenido
        contenido = Frame(base, bg="#e9eef9")
        contenido.pack(fill="both", expand=True, padx=40, pady=20)

        #Título
        Label(contenido, text="Estadísticas / KPIs del sistema",
              font=("Segoe UI", 24, "bold"), bg="#e9eef9", fg="#2146d7")\
            .grid(row=0, column=0, sticky="w")

        Label(contenido, text="Resumen de inventario y solicitudes de salida.",
              font=("Segoe UI", 12, "bold"), bg="#e9eef9", fg="#0f172a")\
            .grid(row=1, column=0, sticky="w", pady=(4, 16))

        #Marco
        marco_kpis = Frame(contenido, bg="#e9eef9")
        marco_kpis.grid(row=2, column=0, sticky="w")

        def crear_tarjeta(parent, titulo, valor):
            tarjeta = Frame(parent, bg="#2146d7", width=220, height=100)
            tarjeta.pack_propagate(False)  # Fijar tamaño
            Label(tarjeta, text=titulo, bg="#2146d7", fg="white",
                  font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=12, pady=(8, 0))
            Label(tarjeta, text=str(valor), bg="#2146d7", fg="white",
                  font=("Segoe UI", 22, "bold")).pack(anchor="w", padx=12, pady=(0, 8))
            return tarjeta
        
        datos = obtener_kpis_principales()

        #Tarjetas
        fila1 = Frame(marco_kpis, bg="#e9eef9")
        fila1.pack(anchor="w", pady=(0, 12))

        crear_tarjeta(fila1, "Total de artículos en inventario", datos["total_articulos"])\
            .pack(side="left", padx=(0, 12))
        crear_tarjeta(fila1, "Stock total (unidades)", datos["stock_total"])\
            .pack(side="left", padx=(0, 12))
        crear_tarjeta(fila1, "Artículos con stock bajo (<=3)", datos["stock_bajo"])\
            .pack(side="left", padx=(0, 12))
        crear_tarjeta(fila1, "Solicitudes generadas hoy", datos["solicitudes_hoy"])\
            .pack(side="left", padx=(0, 12))

        fila2 = Frame(marco_kpis, bg="#e9eef9")
        fila2.pack(anchor="w", pady=(0, 16))

        crear_tarjeta(fila2, "Solicitudes pendientes", datos["solicitudes_pendientes"])\
            .pack(side="left", padx=(0, 12))
        crear_tarjeta(fila2, "Solicitudes atendidas", datos["solicitudes_atendidas"])\
            .pack(side="left", padx=(0, 12))

        ttk.Separator(contenido, orient="horizontal")\
            .grid(row=3, column=0, sticky="ew", pady=(10, 14))

        #Top
        Label(contenido, text="Top 5 materiales más solicitados",
              font=("Segoe UI", 16, "bold"), bg="#e9eef9", fg="#0f172a")\
            .grid(row=4, column=0, sticky="w", pady=(0, 8))

        marco_tabla = Frame(contenido, bg="#e9eef9")
        marco_tabla.grid(row=5, column=0, sticky="nsew")
        contenido.grid_rowconfigure(5, weight=1)
        contenido.grid_columnconfigure(0, weight=1)

        columnas = ("id_articulo", "articulo", "veces")
        tabla = ttk.Treeview(marco_tabla, columns=columnas, show="headings", height=8)
        tabla.heading("id_articulo", text="ID Artículo")
        tabla.heading("articulo",    text="Artículo")
        tabla.heading("veces",       text="Veces solicitado")

        tabla.column("id_articulo", width=100, anchor=CENTER)
        tabla.column("articulo",    width=350, anchor=W)
        tabla.column("veces",       width=140, anchor=CENTER)

        tabla.grid(row=0, column=0, sticky="nsew")
        marco_tabla.grid_rowconfigure(0, weight=1)
        marco_tabla.grid_columnconfigure(0, weight=1)

        #Cargar datos
        filas_top = obtener_top5_materiales()
        for fila in filas_top:
            id_art, art, veces = fila
            tabla.insert("", "end", values=(id_art, art, veces))

        #Boton
        boton_cerrar = Button(contenido, text="Cerrar",
                              bg="#2146d7", fg="white",
                              font=("Segoe UI", 11, "bold"),
                              relief="flat", width=14, cursor="hand2",
                              command=base.destroy)
        boton_cerrar.grid(row=6, column=0, sticky="e", pady=(20, 0))

        #Centrar
        base.update_idletasks()
        w = base.winfo_width()
        h = base.winfo_height()
        x = (base.winfo_screenwidth() // 2) - (w // 2)
        y = (base.winfo_screenheight() // 2) - (h // 2)
        base.geometry(f"{w}x{h}+{x}+{y}")

        base.mainloop()

    except Exception as error:
        print("Error al mostrar la interfaz KPIs, error: {}".format(error))


# Probar ventana si se ejecuta este archivo directo
if __name__ == "__main__":
    Formulario_kpis()
