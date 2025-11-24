#Librerías
import tkinter as tk
from tkinter import *
from tkinter import messagebox
from Conexionbd import CConexion
from menu_almacenista import menu_almacenista
from menu_ingeniero  import menu_ingeniero

#Colores
BG        = "#e9eef9"   
PRIMARY   = "#2146d7"  
TOPBAR_BG = "#bfbfbf"   
TEXT_DARK = "#0f172a"   

def ventana_login():

    # Ventana
    base = Tk()
    base.geometry("1280x900")
    base.title("ITStockManager")
    base.configure(bg=BG)

    #Barra 
    barra = Frame(base, bg=TOPBAR_BG, height=36)
    barra.pack(side="top", fill="x")
    Label(barra, text="ITStockManager", bg=TOPBAR_BG, fg=TEXT_DARK,
          font=("Arial", 10, "bold")).pack(side="left", padx=10)

    #Contenido
    contenido = Frame(base, bg=BG)
    contenido.pack(expand=True)

    #Tarjeta 
    tarjeta = Frame(contenido, bg=PRIMARY)
    tarjeta.grid(row=0, column=0, padx=10, pady=10)
    tarjeta.grid_columnconfigure(0, weight=1)

    #Título
    Label(tarjeta, text="ITStockManager", bg=PRIMARY, fg="white",
          font=("Segoe UI", 20, "bold")).grid(row=0, column=0, padx=40, pady=(26, 6))
    Label(tarjeta, text="by Coppel", bg=PRIMARY, fg="white",
          font=("Segoe UI", 10)).grid(row=1, column=0, padx=40, pady=(0, 10))
    
    entry_opts = dict(width=30, font=("Arial", 12), bg="#b5a86a", relief="flat")
    
    #Etiquetas
    Label(tarjeta, text="Número de empleado", bg=PRIMARY, fg="white",
          font=("Segoe UI", 12, "bold")).grid(row=2, column=0, sticky="w", padx=40, pady=(12, 6))
    tb_num = Entry(tarjeta, **entry_opts)
    tb_num.grid(row=3, column=0, sticky="ew", padx=40)

    Label(tarjeta, text="Contraseña", bg=PRIMARY, fg="white",
          font=("Segoe UI", 12, "bold")).grid(row=4, column=0, sticky="w", padx=40, pady=(12, 6))
    tb_pwd = Entry(tarjeta, **entry_opts, show="•")
    tb_pwd.grid(row=5, column=0, sticky="ew", padx=40)

    #Autenticador
    def autenticar():
        num = tb_num.get().strip()
        pwd = tb_pwd.get().strip()

        if not num or not pwd:
            messagebox.showwarning("ITStockManager", "Ingresa tu número de empleado y contraseña.")
            return

        try:
            cn = CConexion.conexion()
            cur = cn.cursor()
            cur.execute("""
                SELECT rol, nombre
                FROM usuarios
                WHERE num_empleado=%s AND contrasena=%s
                LIMIT 1
            """, (num, pwd))
            fila = cur.fetchone()
            cur.close(); cn.close()

            if not fila:
                messagebox.showerror("ITStockManager", "Credenciales incorrectas.")
                return

            rol, nombre = fila
            base.destroy()

            if rol == "almacenista":
                menu_almacenista()
            else:
                menu_ingeniero()

        except Exception as e:
            messagebox.showerror("ITStockManager", f"Error al iniciar sesión: {e}")

    #Boton
    Button(tarjeta, text="Iniciar sesión", bg="white", fg=PRIMARY,
           font=("Segoe UI", 12, "bold"), relief="flat", width=16, cursor="hand2",
           command=autenticar).grid(row=6, column=0, pady=(18, 8))

    #olvidaste iniciar sension?
    def olvidaste():
        messagebox.showinfo("ITStockManager",
                            "Contacta al administrador para restablecer tus datos.")

    link = Label(tarjeta, text="¿Olvidaste tus datos?", bg=PRIMARY, fg="white",
                 font=("Segoe UI", 9, "underline"), cursor="hand2")
    link.grid(row=7, column=0, pady=(0, 16))
    link.bind("<Button-1>", lambda e: olvidaste())

    #Centrar
    base.update_idletasks()
    w, h = base.winfo_width(), base.winfo_height()
    x = (base.winfo_screenwidth() // 2) - (w // 2)
    y = (base.winfo_screenheight() // 2) - (h // 2)
    base.geometry(f"+{x}+{y}")
    base.mainloop()

if __name__ == "__main__":
    ventana_login()
