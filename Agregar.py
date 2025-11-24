import mysql.connector 
from Conexionbd import *

class AAgregar:
    def Agregar_Articulos(self, articulo,marca,modelo,cantidad, ubicacion):
        try:
            cone = CConexion.conexion()
            cursor = cone.cursor()
            sql = "insert into inventario values(null,%s,%s,%s,%s,%s,%s)"
            valores = (articulo,marca,modelo,int(cantidad),"Disponible", ubicacion)
            cursor.execute(sql,valores)
            cone.commit()
            print(cursor.rowcount,"Registro Ingresado")
            cone.close
        except mysql.connector.Error as error:
            print("Error de ingreso de datos {}".format(error))
