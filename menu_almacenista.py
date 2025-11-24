#Librerias
import tkinter as tk
from tkinter import ttk
from pathlib import Path
from PIL import Image, ImageTk
from Crud import Formulario   
from eliminar import Formulario_eliminar 
from mostrar_inventario import formulario_mostrar
from reportar_faltante import formulario_reportar
from actualizar import formulario_actualizar
from estado_solicitudes import formulario_solicitudes
from kpis_ingeniero import Formulario_kpis

#Colores
FONDO          = "#e9eef9"   #fondo pantalla
PRINCIPAL      = "#2146d7"   #tarjetas y botón
BARRA_SUPERIOR = "#bfbfbf"   #barra superior
TEXTO_OSCURO   = "#0f172a"   #Texto

BASE_DIR = Path(__file__).resolve().parent  # carpeta del archivo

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
def menu_almacenista(
    al_registrar=Formulario,
    al_consultar=formulario_mostrar,
    al_actualizar=formulario_actualizar,
    al_eliminar=Formulario_eliminar,
    al_generar=formulario_solicitudes,
    al_reportar=formulario_reportar,
    al_kpis=Formulario_kpis,
    al_cerrar=lambda win: win.destroy(),
    al_ayuda=lambda: None,
    nombre_alm="Alm. Rudwuin Centeno",

    #Rutas de los iconos 
    icono_registrar="iconos/registrar.png",
    icono_consultar="iconos/consultar.png",
    icono_actualizar="iconos/actualizar.png",
    icono_eliminar="iconos/eliminar.png",
    icono_generar="iconos/generar.png",
    icono_reportar="iconos/reportar.png",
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
    tk.Label(barra, text="ITStockManager", bg=BARRA_SUPERIOR, fg=TEXTO_OSCURO,
             font=("Arial", 9, "bold")).pack(side="left")

    #Usuario
    usuario = tk.Frame(ventana, bg=FONDO)
    usuario.pack(side="top", fill="x", padx=26, pady=(14, 0))
    tk.Label(usuario, text="👤", bg=FONDO, font=("Arial", 16)).pack(side="left")
    tk.Label(usuario, text=f"  {nombre_alm}", bg=FONDO, fg=TEXTO_OSCURO,
             font=("Arial", 15, "bold")).pack(side="left")

    #Contenedor central
    contenedor = tk.Frame(ventana, bg=FONDO)
    contenedor.pack(expand=True)
    cuadricula = tk.Frame(contenedor, bg=FONDO)
    cuadricula.pack()

    #Cargar iconos
    iconos = {
        "registrar":  cargar_icono(icono_registrar),
        "consultar":  cargar_icono(icono_consultar),
        "actualizar": cargar_icono(icono_actualizar),
        "eliminar":   cargar_icono(icono_eliminar),
        "generar":    cargar_icono(icono_generar),
        "reportar":   cargar_icono(icono_reportar),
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
            lbl_icono = tk.Label(tarjeta, text="■", bg=PRINCIPAL, fg="white",
                                 font=("Arial", 42, "bold"))
        lbl_icono.grid(row=0, column=0, pady=(26, 8), padx=22)

        lbl_txt1 = tk.Label(tarjeta, text=texto1, bg=PRINCIPAL, fg="white",
                            font=("Arial", 13, "bold"))
        lbl_txt2 = tk.Label(tarjeta, text=texto2, bg=PRINCIPAL, fg="white",
                            font=("Arial", 13, "bold"))
        lbl_txt1.grid(row=1, column=0)
        lbl_txt2.grid(row=2, column=0, pady=(0, 18))

        #Agregar el clic a mi icono
        for w in (tarjeta, lbl_icono, lbl_txt1, lbl_txt2):
            w.bind("<Button-1>", lambda e: comando())

        return tarjeta

    tarjetas = [
        (iconos["registrar"],  "Registrar", "artículo",              al_registrar),
        (iconos["consultar"],  "Consultar", "existencias",           al_consultar),
        (iconos["actualizar"], "Actualizar","artículo",              al_actualizar),
        (iconos["eliminar"],   "Eliminar",  "artículo",              al_eliminar),
        (iconos["generar"],    "Ver",   "reportes pendientes",        al_generar),
        (iconos["reportar"],   "Reportar",  "faltantes",             al_reportar),
        (iconos["estadisticas"], "Ver",       "estadísticas",  al_kpis),  
    ]

    fila = columna = 0
    for icono, t1, t2, cmd in tarjetas:
        tarjeta = crear_tarjeta(cuadricula, icono, t1, t2, cmd)
        tarjeta.grid(row=fila, column=columna, padx=36, pady=26)
        columna += 1
        if columna == 4:  
            columna = 0
            fila += 1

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

    #Centrar ventana
    ventana.update_idletasks()
    w, h = ventana.winfo_width(), ventana.winfo_height()
    x = (ventana.winfo_screenwidth() // 2) - (w // 2)
    y = (ventana.winfo_screenheight() // 2) - (h // 2)
    ventana.geometry(f"+{x}+{y}")

    return ventana

