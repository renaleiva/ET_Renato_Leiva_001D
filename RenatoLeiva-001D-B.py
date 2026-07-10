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


    
