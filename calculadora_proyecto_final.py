from codigo2 import aprobados
"""importacion de una funcion del segundo codigo para este codigo """

def calcular_promedio(calificacion1, calificacion2, calificacion3):
    """funcion que calcula el promedio de las calificaciones"""
    return (calificacion1 + calificacion2 + calificacion3) / 3


def evaluar_desempeno(promedio):
    """funcion que evalua el desempeno del estudiante"""
    if promedio >= 9:
        print("Excelente")
    elif promedio >= 8:
        print("Muy bien")
    elif promedio >= 7:
        print("Trata de mejorar")
    else:
        print("Reprobado")


def generar_reporte(datos):
    """funcion que muestra los datos de los estudiantes registrados"""
    for i, fila in enumerate(datos):
        print(i + 1, fila)

        
        
def archivando(datos):
    with open ("calificaciones registradas.txt", "w") as archivo:
        for fila in datos:
            archivo.write(",".join(str(dato) for dato in fila) + "\n")
            
"""la matriz para guardar los nombres y las calificaciones"""
matriz = []


def main():
    """menu"""
    continuar = True

    while continuar:
        print("MENU GESTION ACADEMICA")
        print("1. Calcular promedio y evaluar estudiante")
        print("2. Generar reporte")
        print("3. Guardar calificaciones")
        print("4. Estudiantes aprobados")
        print("5. Salir")

        opcion = input("Seleccione una opcion (1-5): ")

        match opcion:
            case "1":
                nombres = []
                calificaciones = []

                """se piden los nombres y calificaciones de 5 estudiantes (pueden ser mas)"""
                for i in range(5):
                    persona = input("Ingrese su nombre: ")
                    persona = persona.upper()

                    c1 = float(input("Ingrese la PRIMERA calificacion: "))
                    c2 = float(input("Ingrese la SEGUNDA calificacion: "))
                    c3 = float(input("Ingrese la TERCERA calificacion: "))

                    """se calcula el promedio de cada estudiante"""
                    promedio = calcular_promedio(c1, c2, c3)

                    nombres.append(persona)
                    calificaciones.append([c1, c2, c3])

                    """ se usa str para convertir los datos a texto"""
                    texto = str(persona)
                    string = "estudiante: " + texto

                    print(string)
                    print("El resultado del promedio es:", promedio)

                    """se evalua el desempeno segun el promedio obtenido"""
                    evaluar_desempeno(promedio)

                    """se almacenan los datos en la matriz general"""
                    matriz.append([persona, c1, c2, c3, promedio])

            case "2":
                """se genera el reporte con los estudiantes registrados"""
                if len(matriz) > 0:
                    generar_reporte(matriz)
                else:
                    print("no hay estudiantes registrados")

            case "3":
                archivando(matriz)
                print("guardado")
            case "4":
                if len(matriz) > 0:
                    aprobados1 = aprobados(matriz)
                    print("estudiantes aprobados: ")
                    
                    for nombre in aprobados1:
                        print(nombre)
                else:
                    print("no hay estudiantes registrados")
            
                
            case "5":
                print("adios")
                continuar = False 

            case _:
                print("Ingrese una opcion valida")

main()