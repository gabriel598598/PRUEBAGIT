#manejadores de excepciones en python

# try, except, else, finally, raise


#try + except + else + finally

try:
    archivo = open("datos.txt")
    contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe.")
else:
    print("Archivo leído correctamente.")
finally:
    print("Cerrando conexión...")
