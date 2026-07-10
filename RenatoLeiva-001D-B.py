def validar_titulo(titulo):
    if titulo == " ":
        
        return False
    else:
        print(f"Titulo {titulo} guardado con exito.")
        return True


def validar_genero(genero):
    if genero == " ":
      return False
    else:
      return True


def validar_duracion(duracion_min):
    if duracion_min <= 0:
        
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
        
        return False
    


def validar_idioma(idioma):
    if idioma == " ":
        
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
        
        return False
    else:
        print("Precio agregado correctamente.")
        return True


def validar_cupos(cupos):
    if cupos <= 0:
        
        return False
    else:
        print("Cupo guardado correctamente.")
        return True


def leer_opcion():
    try:
        opcion = input("Ingrese una opcion (1 -6): ")
        if 1<= opcion <=6:
            return opcion
        
            
    except ValueError:
        print("Error, la opcion debe ser un numero entero valido.")
        return 


def cupos_genero(genero, peliculas, cartelera):


    genero = genero.lower()

    for genero in peliculas:
        buscar_codigo = genero[cartelera][2]
        buscar_codigo += 1 
        print(f"Los cupos disponibles de esta pelicula son de {buscar_codigo}")
        return True       


def busqueda_precio(p_min, p_max, cartelera):
    for p_min, p_max in cartelera:
        dentro_rango = p_min,p_max[cartelera][0]
        cupo_disp = [cartelera][1]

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
        nuevo_precio = buscar_codigo[cartelera][1]
        nuevo_precio += buscar_codigo[cartelera][1].append()
        return True
    else:
        return False
    

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos, peliculas, cartelera):
    if agregar_pelicula == True:
        agregar_pelicula += peliculas



def eliminar_pelicula(codigo, cartelera, peliculas):
    buscar_codigo = buscar_codigo.lower()
    if buscar_codigo == True:
        eliminar_codigo = buscar_codigo[cartelera][1].pop()
        eliminar_codigo = buscar_codigo[peliculas][2].pop()
        return True
    else:
        return False


def main():

 while True:

   
    
    
    peliculas = {
 'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
 'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
 'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
 'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
 'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
 'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
    }

    
    cartelera = {
 'P101': [5990, 40],
 'P102': [7990, 0],
 'P103': [4990, 25],
 'P104': [6990, 12],
 'P105': [8990, 8],
 'P106': [7490, 3],
    }



    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")

    
    opcion = int(input("Ingrese una opcion del 1 al 6: "))
    if opcion == leer_opcion:
        continue
    
    
    if opcion == 1:
        genero = input("Ingrese el nombre del genero para ver el cupo disponible: ")

        cupos_genero(genero, peliculas, cartelera)
        
    
    elif opcion == 2:
        p_min = int(input("Ingrese el precio minimo que desea corroborar: "))
        p_max = int(input("Ingrese el precio maximo que desea corroborar: "))
        if busqueda_precio == False:
            print("Error, no hay peliculas en ese rango de precio.")
        else:
            print(f"Peliculas que estan en el rango de precio: {busqueda_precio}")
            print(f"Cupos disponibles de {busqueda_precio} = {buscar_codigo}.")
           

    
    
    elif opcion == 3:
        codigo = int(input("Ingrese el codigo de la pelicula que desea actualizar: "))
        if actualizar_precio == False:
            print("El codigo no existe.")
        else:
            actualizar_precio(codigo)
            print(f"Precio actualizado: {actualizar_precio}")
            
    
    
    elif opcion == 4:
        codigo = int(input("Ingrese el codigo de la pelicula que desea agregar: "))
        if codigo == " ":
            print("Error, el codigo no puede estar en blanco.")

        titulo = validar_titulo
        if validar_titulo == False:
            print("Error el titulo no puede estar vacio.")
        genero = validar_genero
        if validar_genero == False:
            print("Error, el genero no puede estar vacio ni tener espacion en blanco.")
        validar_duracion = validar_duracion
        if validar_duracion == False:
            print("Error, la duracion debe ser un numero entero y mayor a 0.")
        clasificacion = clasificacion_audiencia
        if clasificacion_audiencia == False:
            print("Error, la clasificacion debe ser exclusivamente 'A', 'B' o 'C'.")
        idioma = validar_idioma
        if validar_idioma == False:
            print("Error, el idioma no puede estar en blanco.")
        es_3D = validar_3D
        if validar_3D == False:
            print("Error, solo puede ingresar si o no.")
        precio = validar_precio
        if validar_precio == False:
            print("Error, el precio debe ser un numero entero mayor a 0.")
        cupos = validar_cupos 
        if validar_cupos == False:
            print("Error, los cupos a ingresar deben ser mayor a 0")   
        
    
    
    elif opcion == 5:
        codigo = int(input("Ingrese el codigo a eliminar: "))
        if codigo <= 0:
            print("Error, el codigo debe ser mayor a 0.")
        eliminar_pelicula(codigo)
        print(f"La pelicula {eliminar_pelicula} ha sido eliminada.")

    
    
    elif opcion == 6:
        print("Programa finalizado.")
    
    break


main()                        


   









       




    
