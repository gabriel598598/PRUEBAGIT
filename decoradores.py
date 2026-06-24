
#Decorador en python


#Función decoradora(definir el decorador)
def decorador(func):      # 1️⃣ FUNCIÓN DECORADORA
    def envoltura():      # 2️⃣ FUNCIÓN INTERNA (la nueva función)
        print("antes")    # 3️⃣ Código extra (opcional)
        func()            # 4️⃣ Llamada a la función original (opcional)
        print("despues")  # 5️⃣ Código extra (opcional)
    return envoltura      # 6️⃣ DEVOLVER la nueva función

#La sintaxis para aplicar el decorador(aplicar)
@decorador
def saludar():
    print("ahora")

#Ejecutar la función decorada
saludar()

