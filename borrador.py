while True:

     nombredeproduct= input("\nHola ¡Bienvenido al Inventario!\nIngrese su producto: ")     #Este mensaje busca ser amigable con el usuario,Esta pegado con "\n" Para no hacer tantos prints.
     preciodeproduct= float(input("Coloque el precio de su producto: "))
     cantidadproduct= int(input("Coloca la cantidad de productos: "))
     Total= preciodeproduct*cantidadproduct
     print(f"Tu",nombredeproduct, "vale",Total)
     
     continuar = input("¿Deseas seguir? (Si/No): ").lower()

     if continuar != "si":
          break
          
