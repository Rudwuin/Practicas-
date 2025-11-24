import mysql.connector

class CConexion:
    def conexion():
        try:
            #Datos de mi conexion
            conexionbd = mysql.connector.connect(user='root',password='1346798520',host='127.0.0.1',database='inventario_db',port='3306')
            print("Conexion Correcta")

            return conexionbd
        #Mostrar error
        except mysql.connector.Error as error:
            print("Error al conectarse a la base de datos {}",format(error))