# Se crea una lista [] vacía para guardar las notas.

notas = []

# Se inicia un bucle infinito para que el programa siempre muestre el menú.

while True:

# Muestra el menú principal cada vez que inicia el ciclo. "\n" sólo hace salto de línea.   

   print("\nGestor de Notas")
   print("1.- Ver notas")
   print("2.- Agregar nota")
   print("3.- Eliminar nota")
   print("4.- Salir")

# Pide al usuario que escriba un número del menú (1-4).

   opcion = input("Elige una opción:")

# Si la opción es 1 revisa si la lista está vacía. Si hay contenido, se usa enumerate(notas,1) para mostrar 
# cada nota con un número.

   if opcion == "1":
        if notas:
            for i, nota in enumerate(notas,1):
                print(f"{i}.{nota}")
        else:
            print("No hay notas.")   

# Pide al usuario el texto de la nueva nota. append() la añade al final de la lista.

   elif opcion == "2":
    nueva = input("Escribe tu nota:")
    notas.append(nueva)
    print("Nota agregada.")

# Pide al usuario el número de la nota a borrar. Se valida que el número exista en la lista (0 <= num < len(notas)).
# Si es válid, se usa pop() para eliminar la nota en esa posición y se guarda en "eliminada" para mostrarla.

   elif opcion == "3":
    num = int(input("Número de nota a eliminar:")) - 1
    if 0 <= num < len(notas):
        eliminada = notas.pop(num)
        print("Nota eliminada: {eliminada}")
    else:
        print("Número inválido.")   

# Eligiendo "4" el programa usa break para salir del bucle infinito while True. Termina el programa.

   elif opcion == "4": 
      break

# Si el usuario escribe algo que no sea 1-4, se muestra aviso y el ciclo vuelve a empezar.

else:
  print("Opción no válida. Por favor, verifica.")

