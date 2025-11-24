#Librerias
import tkinter as tk
from tkinter import ttk
from pathlib import Path
from PIL import Image, ImageTk  
from mostrar_inventario import formulario_mostrar
from mostrar_solicitudes import formulario_estado_ing
from salida_equipo import formulario_salida
from editar import formulario_editar
from kpis_ingeniero import Formulario_kpis

#Colores
FONDO        = "#e9eef9"   
PRINCIPAL    = "#2146d7"   
BARRA_SUPERIOR = "#bfbfbf" 
TEXTO_OSCURO = "#0f172a"   

BASE_DIR = Path(__file__).resolve().parent  

#Función para que pueda cargar mis iconos
def cargar_icono(ruta_relativa, tamaño=(150, 150)):
    ruta = (BASE_DIR / ruta_relativa).resolve()
    print("Cargando icono:", ruta)
    if not ruta.exists():
        print("No existe el icono:", ruta)
        return None
    try:
        imagen = Image.open(ruta)
        imagen = imagen.resize(tamaño, Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(imagen)
    except Exception as e:
        print(f"Error cargando {ruta.name}: {e}")
        return None
#Ventana principal
def menu_ingeniero(
    al_consultar=formulario_mostrar,
    al_reportes=formulario_salida,
    al_editar=formulario_editar,
    al_estado=formulario_estado_ing,
    al_kpis=Formulario_kpis,  
    al_cerrar=lambda win: win.destroy(),
    al_ayuda=lambda: None,
    nombre_ing="Ing. Rudwuin Centeno",
    icono_consultar="iconos/consultar.png",
    icono_reportes="iconos/reportes.png",
    icono_editar="iconos/editar.png",
    icono_estado="iconos/estado.png",
    icono_estadisticas="iconos/estadisticas.png",
):
#Configuracion de la ventana    
    ventana = tk.Tk()
    ventana.title("ITStockManager")
    ventana.geometry("1280x900")
    ventana.configure(bg=FONDO)
    ventana.minsize(1000, 600)

    #Barra
    barra = tk.Frame(ventana, bg=BARRA_SUPERIOR, height=45)
    barra.pack(side="top", fill="x")
    tk.Label(barra, text="ITStockManager", bg=BARRA_SUPERIOR, fg=TEXTO_OSCURO, font=("Arial", 9, "bold")).pack(side="left")

    #Usuario
    usuario = tk.Frame(ventana, bg=FONDO)
    usuario.pack(side="top", fill="x", padx=26, pady=(14, 0))
    tk.Label(usuario, text="👤", bg=FONDO, font=("Arial", 16)).pack(side="left")
    tk.Label(usuario, text=f"  {nombre_ing}", bg=FONDO, fg=TEXTO_OSCURO, font=("Arial", 15, "bold")).pack(side="left")

    #Contenedor central
    contenedor = tk.Frame(ventana, bg=FONDO)
    contenedor.pack(expand=True)
    cuadricula = tk.Frame(contenedor, bg=FONDO)
    cuadricula.pack()

    #Cargar iconos 
    iconos = {
        "consultar": cargar_icono(icono_consultar),
        "reportes":  cargar_icono(icono_reportes),
        "editar":    cargar_icono(icono_editar),
        "estado":    cargar_icono(icono_estado),
        "estadisticas": cargar_icono(icono_estadisticas),
    }

    #Iconos clickeables
    def crear_tarjeta(padre, icono, texto1, texto2, comando):
        tarjeta = tk.Frame(padre, bg=PRINCIPAL, bd=0)
        tarjeta.configure(width=200, height=235)
        tarjeta.grid_propagate(False)

        if icono:
            lbl_icono = tk.Label(tarjeta, image=icono, bg=PRINCIPAL)
            lbl_icono.image = icono
        else:
            lbl_icono = tk.Label(tarjeta, text="■", bg=PRINCIPAL, fg="white", font=("Arial", 42, "bold"))
        lbl_icono.grid(row=0, column=0, pady=(26, 8), padx=22)

        lbl_txt1 = tk.Label(tarjeta, text=texto1, bg=PRINCIPAL, fg="white", font=("Arial", 13, "bold"))
        lbl_txt2 = tk.Label(tarjeta, text=texto2, bg=PRINCIPAL, fg="white", font=("Arial", 13, "bold"))
        lbl_txt1.grid(row=1, column=0)
        lbl_txt2.grid(row=2, column=0, pady=(0, 18))

        #Agregar el clic a mi icono
        for w in (tarjeta, lbl_icono, lbl_txt1, lbl_txt2):
            w.bind("<Button-1>", lambda e: comando())

        return tarjeta

    #Tarjetas 
    tarjetas = [
        (iconos["consultar"],    "Consultar", "existencias",  al_consultar),
        (iconos["reportes"],     "Generar",   "reportes",      al_reportes),
        (iconos["editar"],       "Editar",    "reporte",       al_editar),
        (iconos["estado"],       "Estado del","reporte",       al_estado),
        (iconos["estadisticas"], "Ver",       "estadísticas",  al_kpis),  
    ]
    posiciones = {
        0: (0, 0), # Consultar
        1: (0, 1), # Generar
        2: (1, 0), # Editar
        3: (1, 1), # Estado del reporte
        4: (0, 4), # Estadísticas 
    }
    for idx, (icono, t1, t2, cmd) in enumerate(tarjetas):
        tarjeta = crear_tarjeta(cuadricula, icono, t1, t2, cmd)
        fila, columna = posiciones[idx]
        tarjeta.grid(row=fila, column=columna, padx=28, pady=26)

    #Boton Cerrar sesion 
    tk.Button(
        contenedor, text="Cerrar sesión",
        bg=PRINCIPAL, fg="white", relief="flat",
        width=16, height=1, cursor="hand2",
        command=lambda: al_cerrar(ventana)
    ).pack(pady=(8, 18))

    #Ayuda
    ayuda = tk.Frame(ventana, bg=FONDO)
    ayuda.pack(side="bottom", fill="x", padx=18, pady=8)
    enlace_ayuda = tk.Label(ayuda, text="¿Necesitas ayuda?", bg=FONDO, fg=PRINCIPAL,
                            font=("Arial", 14, "underline"), cursor="hand2")
    enlace_ayuda.pack(side="right")
    enlace_ayuda.bind("<Button-1>", lambda e: al_ayuda())
