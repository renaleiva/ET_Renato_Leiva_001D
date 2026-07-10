def validar_titulo(titulo):
    if titulo == "":
        print("Error, el titulo no puede estar en blanco.")
        return False
    else:
        print(f"Titulo {titulo} guardado con exito.")

def validar_genero(genero):
    if genero == "":
      print("Error, el genero no puede estar en blanco")
      return False
    else:
        print(f"Genero {genero} guardado con exito.")
        return True

def validar_duracion(duracion_min):
    if duracion_min <= 0:
        print("Error, el numero debe ser un entero mayor a 0.")
        return False
    else:
        print("Duracion {duracion_min} guardada con exito")
        return True 

def clasificacion_audiencia(clasificacion):
    clasificacion = clasificacion.lower()
    if clasificacion == "A" or clasificacion == "B" or clasificacion == "C":
        print(f"Felicidades clasificacion {clasificacion} guardada con exito.")
        return True
    else:
        print("Error, la clasificacion debe estar entre 'A', 'B', 'C'.") 

def validar_idioma(idioma):
    if idioma == "":
        print("Error, el idioma no puede estar en blanco.")
        return False
    else:
        print(f"Idioma {idioma} guaradado con exito.")
        return True

def validar_3D(es_3d):
    if es_3d == "si":
        print("Funcion 3D.")
        return True
    else:
        if es_3d == "no":
            print("Funcion no es 3D")
            return False

def validar_precio(precio):
    if precio <= 0:
        print("Error, el precio debe ser un numero entero mayor a 0.")
        return False
    else:
        print("Precio agregado correctamente.")
        return True

def validar_cupos(cupos):
    if cupos <= 0:
        print("Error, el cupo debe ser un numero entero mayor a 0.")
        return False
    else:
        print("Cupo guardado correctamente.")
        return True

def leer_opcion():
    try:
        opcion = input("Ingrese una opcion (1 -6): ")
        if 1<= opcion <=6:
            return opcion
        else:
            print("Error, la opcion debe estar entre 1 0 6.")
    except ValueError:
        print("Error, la opcion debe ser un numero entero valido.")

def cupos_genero(genero, peliculas, cartelera):


    genero = genero.lower()

    for genero in peliculas:
        buscar_codigo = cartelera[2]
        buscar_codigo += 1 
        return True       

def busqueda_precio(p_min, p_max, cartelera):
    for p_min, p_max in cartelera:
        dentro_rango = cartelera[0]
        cupo_disp = cartelera[1]

        if p_min < dentro_rango < p_max:
            return dentro_rango
        else:
            print("No hay peliculas en ese rango de precios.")

        if cupo_disp != 0:
            return cupo_disp

        print(f"Peliculas que estan en el rango de precio: {dentro_rango}")
        print(f"Cupos disponibles de {dentro_rango} = {cupo_disp}.")
        return True
    
def buscar_codigo(codigo, cartelera):
    for codigo in cartelera:
        return True
    else:
        return False
    
def actualizar_precio(codigo, nuevo_precio,cartelera):
    buscar_codigo = buscar_codigo.lower()
    if buscar_codigo == False:
        nuevo_precio = cartelera[1]
        nuevo_precio += cartelera[1].append()
        return True
    else:
        return False
    
def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos)


def eliminar_pelicula(codigo):
    



       




    
