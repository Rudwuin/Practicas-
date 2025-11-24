#Librerías
import tkinter as tk
from tkinter import *
from tkinter import ttk, messagebox
from Conexionbd import *

def cargar_catalogo(query):
    cn = CConexion.conexion()
    cur = cn.cursor()
    cur.execute(query)
    filas = cur.fetchall()
    cur.close()
    cn.close()
    return filas

def buscar_reporte(folio):
    sql = """ SELECT
            s.id_solicitud, s.folio, s.fecha, s.estado,
            s.id_articulo, i.articulo, i.marca, i.modelo,
            s.cantidad,
            s.id_destino, d.nombre  AS destino,
            s.id_motivo,  m.nombre  AS motivo,
            s.solicitante
        FROM solicitudes_salida s
        JOIN inventario      i ON i.id = s.id_articulo
        JOIN destinos        d ON d.id_destino = s.id_destino
        JOIN motivos_salida  m ON m.id_motivo  = s.id_motivo
        WHERE s.folio = %s
        LIMIT 1
    """
    cn = CConexion.conexion()
    cur = cn.cursor()
    cur.execute(sql, (folio,))
    fila = cur.fetchone()
    cur.close()
    cn.close()
    return fila  

def actualizar_reporte_en_bd(id_solicitud, id_articulo, id_destino, id_motivo):
    sql = """
        UPDATE solicitudes_salida
           SET id_articulo = %s, id_destino = %s, id_motivo = %s
         WHERE id_solicitud = %s AND estado = 'pendiente'
    """
    cn = CConexion.conexion()
    cur = cn.cursor()
    cur.execute(sql, (id_articulo, id_destino, id_motivo, id_solicitud))
    filas = cur.rowcount
    cn.commit()
    cur.close()
    cn.close()
    return filas 

def formulario_editar():
    try:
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
        contenido.pack(fill="both", expand=True, padx=40, pady=20)

        #Titulos
        Label(contenido, text="Editar reporte",
              font=("Segoe UI", 24, "bold"), bg="#e9eef9", fg="#2146d7")\
            .grid(row=0, column=0, sticky="w")
        Label(contenido, text="Modifique los siguientes campos para completar su solicitud.",
              font=("Segoe UI", 12, "bold"), bg="#e9eef9", fg="#0f172a")\
            .grid(row=1, column=0, sticky="w", pady=(6, 18))

        #GroupBox
        gb = Frame(contenido, bg="#e9eef9")
        gb.grid(row=2, column=0, sticky="w")

        #Estilos de entradas
        entry_opts = dict(width=42, font=("Arial", 12), bg="#e7d236", relief="flat")
        pad_label = dict(sticky="w", pady=(0, 4))
        pad_entry = dict(sticky="w", pady=(0, 14))

        #Folio
        Label(gb, text="Folio de reporte", font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=0, column=0, **pad_label)
        tb_folio = Entry(gb, **entry_opts)
        tb_folio.grid(row=1, column=0, **pad_entry)

        # Fecha
        Label(gb, text="Fecha", font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=2, column=0, **pad_label)
        tb_fecha = Entry(gb, width=42, font=("Arial", 12), relief="flat", state="readonly")
        tb_fecha.grid(row=3, column=0, **pad_entry)

        #Destino
        Label(gb, text="Destino", font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=4, column=0, **pad_label)
        cb_destino = ttk.Combobox(gb, state="readonly", width=39)
        cb_destino.grid(row=5, column=0, **pad_entry)

        #Motivo
        Label(gb, text="Motivo de solicitud", font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=6, column=0, **pad_label)
        cb_motivo = ttk.Combobox(gb, state="readonly", width=39)
        cb_motivo.grid(row=7, column=0, **pad_entry)

        #ID material 
        Label(gb, text="Tipo de material (ID artículo)", font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=8, column=0, **pad_label)
        tb_id_art = Entry(gb, **entry_opts)
        tb_id_art.grid(row=9, column=0, **pad_entry)

        #Solicitante
        Label(gb, text="¿Quién solicita?", font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=10, column=0, **pad_label)
        tb_solicitante = Entry(gb, width=42, font=("Arial", 12), relief="flat", state="readonly")
        tb_solicitante.grid(row=11, column=0, **pad_entry)

        #Estado
        Label(gb, text="Estado actual", font=("Segoe UI", 14, "bold"), bg="#e9eef9").grid(row=12, column=0, **pad_label)
        tb_estado = Entry(gb, width=42, font=("Arial", 12), relief="flat", state="readonly")
        tb_estado.grid(row=13, column=0, **pad_entry)

        #Catálogos
        destinos = cargar_catalogo("SELECT id_destino, nombre FROM destinos ORDER BY nombre ASC")
        motivos  = cargar_catalogo("SELECT id_motivo, nombre FROM motivos_salida ORDER BY nombre ASC")

        map_destino_id2txt = {i: f"{i} - {n}" for i, n in destinos}
        map_motivo_id2txt  = {i: f"{i} - {n}" for i, n in motivos}
        map_destino_txt2id = {f"{i} - {n}": i for i, n in destinos}
        map_motivo_txt2id  = {f"{i} - {n}": i for i, n in motivos}

        cb_destino["values"] = [map_destino_id2txt[i] for i, _ in destinos]
        cb_motivo["values"]  = [map_motivo_id2txt[i]  for i, _ in motivos]

        #Busqueda
        current_id_solicitud = {"val": None} 

        def cargar_reporte():
            folio = tb_folio.get().strip()
            if not folio:
                messagebox.showwarning("ITStockManager", "Ingresa el folio.")
                return

            fila = buscar_reporte(folio)
            if not fila:
                messagebox.showwarning("ITStockManager", "No se encontró el folio indicado.")
                return

            #Desempaquetar
            (id_sol, folio, fecha, estado,
             id_art, art, marca, modelo,
             cant, id_dest, dest_nom,
             id_mot, mot_nom, solicit) = fila

            current_id_solicitud["val"] = id_sol

            #Mostrar fecha / solicitante / estado
            tb_fecha.config(state="normal"); tb_fecha.delete(0, END); tb_fecha.insert(0, str(fecha)); tb_fecha.config(state="readonly")
            tb_solicitante.config(state="normal"); tb_solicitante.delete(0, END); tb_solicitante.insert(0, solicit); tb_solicitante.config(state="readonly")
            tb_estado.config(state="normal"); tb_estado.delete(0, END); tb_estado.insert(0, estado); tb_estado.config(state="readonly")

            #Colocar destino y motivo 
            cb_destino.set(map_destino_id2txt.get(id_dest, ""))
            cb_motivo.set(map_motivo_id2txt.get(id_mot, ""))

            #ID material
            tb_id_art.delete(0, END)
            tb_id_art.insert(0, str(id_art))
            if str(estado).lower() != "pendiente":
                messagebox.showinfo("ITStockManager", "Este reporte no está 'pendiente' y no se puede editar.")
        
        #Botón buscar
        btn_buscar = Button(gb, text="Buscar por folio", bg="#2146d7", fg="white",
                            font=("Segoe UI", 12, "bold"), relief="flat", width=18, cursor="hand2",
                            command=cargar_reporte)
        btn_buscar.grid(row=1, column=1, padx=(12, 0))

        def guardar_cambios():
            id_sol = current_id_solicitud["val"]
            if not id_sol:
                messagebox.showwarning("ITStockManager", "Primero busca y carga un folio.")
                return
            if tb_estado.get().strip().lower() != "pendiente":
                messagebox.showwarning("ITStockManager", "Solo se puede editar un reporte en estado 'pendiente'.")
                return
            txt_dest = cb_destino.get().strip()
            txt_mot  = cb_motivo.get().strip()
            try:
                id_dest = map_destino_txt2id[txt_dest]
                id_mot  = map_motivo_txt2id[txt_mot]
            except KeyError:
                messagebox.showwarning("ITStockManager", "Selecciona destino y motivo válidos.")
                return

            #ID artículo
            id_art_txt = tb_id_art.get().strip()
            if not id_art_txt.isdigit():
                messagebox.showwarning("ITStockManager", "El ID de material debe ser numérico.")
                return
            id_art = int(id_art_txt)
            try:
                filas = actualizar_reporte_en_bd(id_sol, id_art, id_dest, id_mot)
                if filas == 1:
                    messagebox.showinfo("ITStockManager", "Reporte actualizado correctamente.")
                else:
                    messagebox.showwarning("ITStockManager", "No se actualizó. Verifica que siga en 'pendiente'.")
            except Exception as e:
                messagebox.showerror("ITStockManager", f"Error al actualizar: {e}")

        #Botón Enviar
        acciones = Frame(contenido, bg="#e9eef9")
        acciones.grid(row=3, column=0, sticky="w", pady=(8, 0))

        Button(acciones, text="Enviar reporte", bg="#2146d7", fg="white",
               relief="flat", font=("Segoe UI", 12, "bold"),
               width=18, cursor="hand2", command=guardar_cambios)\
            .grid(row=0, column=0)

        #Botón Volver
        Button(contenido, text="Volver al menú", bg="#2146d7", fg="white",
               relief="flat", font=("Segoe UI", 10, "bold"),
               width=16, cursor="hand2", command=base.destroy)\
            .grid(row=4, column=0, pady=(24, 0))

        #Centrar
        base.update_idletasks()
        w, h = base.winfo_width(), base.winfo_height()
        x = (base.winfo_screenwidth() // 2) - (w // 2)
        y = (base.winfo_screenheight() // 2) - (h // 2)
        base.geometry(f"+{x}+{y}")

    except Exception as error:
        print("Error al mostrar la interfaz, error: {}".format(error))
