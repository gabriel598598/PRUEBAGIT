#args en python


#Ejemplo sin *ärgs
def sumar(a, b, c):#parametro
   total = (a + b + c)#suma de valores
   print("ResultadO sin *args=", total)
sumar(5, 2, 3, 5)#argumentos

#---------------------------------------------------------

#Ejemplo con *args
def sumar(*args):#parametro
    total = sum(args)#suma
    print("Resultado con *args=", total)

sumar(1, 2, 3)#argumentos

