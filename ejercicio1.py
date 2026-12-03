from opciones import menu
from funciones import buscar_atleta

nombre=[]
edad=[]
rendimiento=[]

activo = False



atleta_total = []

menu()

opt = int(input('Ingrese una opcion: '))

while opt != 6:

    if opt == 1:
        try:
         nombre_atleta = input('Ingrese el nombre del atleta: ').lower().strip()
         if ' ' not in nombre_atleta:
           print('Nombre aceptado')
           nombre.append(nombre_atleta)
         else:
           print('intente nuevamente. ')
        except ValueError:
           print('intente nuevamente')
        else:
         try:     
          edad_atleta = int(input('Ingrese la edad del atleta: '))
          if edad_atleta > 0:
           print('Edad aceptada')
           edad.append(edad_atleta)
           
          else:
             print('Intente nuevamente. ')
         except ValueError:
            print('Intente nuevamente.')

         else:
         
           rendimiento_atleta = float(input('Ingrese el rendimiento del atleta '))
         if rendimiento_atleta > 0:
                    print('Edad aceptada')
                    rendimiento.append(rendimiento_atleta)
                    print(rendimiento)
         else:
             print('Intente nuevamente. ')
 
        atleta = {
        'Nombre': nombre_atleta,
        'Edad': edad_atleta,
        'Rendimiento': rendimiento_atleta,
        'Estado': activo
        }
    
        atleta_total.append(atleta)
    

    elif opt == 2:
      
     

     nombre_buscar = input('Ingrese el nombre del atleta: ').lower().strip()

     posicion_lista = buscar_atleta(atleta_total, nombre_buscar)

     if posicion_lista != -1:
        print('Atleta encontrado')
        print('Nombre:', atleta_total[posicion_lista]['Nombre'])
        print('Edad:', atleta_total[posicion_lista]['Edad'])
        print('Rendimiento:', atleta_total[posicion_lista]['Rendimiento'])

        if atleta_total[posicion_lista]['Estado']:
            print('Estado: Activo')
        else:
            print('Estado: Inactivo')

     else:
        print('Atleta no encontrado')

    elif opt == 3:
    

       nombre_buscar = input('Ingrese el nombre del atleta que desea eliminar: ').lower().strip()

       posicion_lista = buscar_atleta(atleta_total, nombre_buscar)

       if posicion_lista != -1:
            atleta_total.pop(posicion_lista)
            print('Atleta eliminado correctamente.')

       else:
           print(f"El atleta '{nombre_buscar}' no se encuentra registrado.")

    elif opt == 4:
     print('Actualizar estado')
    elif opt == 5:
   
     print('=== LISTA DE ATLETAS ===')

     if len(atleta_total) == 0:
        print('No hay atletas registrados. ')

     else:
        for atleta in atleta_total:

            print('----------------------')
            print('Nombre:', atleta['Nombre'])
            print('Edad:', atleta['Edad'])
            print('Rendimiento:', atleta['Rendimiento'])

            if atleta['Estado'] == True:
                print('Estado: ACTIVO ')
            else:
                print('Estado: INACTIVO ')

            print('----------------------')

    else:
       print('Ingrese una opcion del menu. ')
       

    menu()

    opt = int(input('Ingrese una opcion: '))

print('Gracias por usar el sistema. Vuelva Pronto')
    
    
    
