def buscar_atleta(lista, nombre_buscar):

    for i in range(len(lista)):

        if lista[i]['Nombre'] == nombre_buscar:
            return i

    return -1

def actualizar_estado(lista):

    for atleta in lista:

        if atleta['Rendimiento'] >= 7.5:
            atleta['Estado'] = True

        else:
            atleta['Estado'] = False