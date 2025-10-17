#calculadora de ganancia
ini = str(input("ingres i para iniciar:"))
c = 0
ini1 ="c"
if ini == "i":
    if ini1 == "c" :
       while ini1 == "c":
          print("gastos")
          gast = float(input("ingrese el valor:"))
          c = c+gast
          ini1 = str(input("precione c para continuar o p para agregar el porcentaje:"))
       

       while ini1 == "p":
         print("porcentaje")
         por = float(input("ingrese el porcentaje:"))
         por = por/100
         c = c+(c*por)
         ini1 = str(input("precione t para agregar la antidad de produtos:"))
    

       while ini1 == "t":
         print("cantidad de productos")
         pro = float(input("ingrese la cantidad de productos:")) 
         c = (c/pro) 
         ini1 = str(input("presione s para salir"))

        
       if ini1 == "s":
         print("el precio de cada produto es de:",c)