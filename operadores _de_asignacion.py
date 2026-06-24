#operadores de asignacion

a=7; b=2
print("Operadores de asignación")

x=a; x+=b;  print("x+=", x)  # 9

x=a; x-=b;  print("x-=", x)  # 5
x=a; x*=b;  print("x*=", x)  # 14
x=a; x/=b;  print("x/=", x)  # 3.5 da cuántas veces cabe b en x
x=a; x%=b;  print("x%=", x)  # 1   da lo que sobra después de dividir
x=a; x//=b; print("x//=", x) # 3   Divide y se queda solo con la parte entera del resultado.
x=a; x**=b; print("x**=", x) # 49  Calcula 7 elevado a 2
x=a; x&=b;  print("x&=", x)  # 2   Solo deja los bits que son 1 en ambos números
x=a; x|=b;  print("x|=", x)  # 7   Si alguno tiene un bit en 1, el resultado también tiene 1
x=a; x^=b; print("x^=", x)   # 5   Cambia los bits: 1 si son distintos, 0 si son iguales
x=a; x>>=b; print("x>>=", x) # 1   Equivale a dividir entre 2**b
x=a; x<<=b; print("x<<=", x) # 28  Equivale a multiplicar por 2**b