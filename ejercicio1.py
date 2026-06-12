""" El complejo educacional “Chile 2030”, desea realizar una
aplicación computacional que le permita registrar en sus
establecimientos los alumnos a sus cursos.

Por tal razón le ha solicitado que cree un programa que le permita
a coordinación estudiantil registrar los alumnos que pertenezcan a
un curso en particular.
Como prototipo, usted desarrolla un algoritmo que permite
almacenar un número variable de alumnos a un curso, pero con
un máximo de 30 por curso.
Construya el código que responda a los siguientes resultados """

while True:
    try:
        cantidad_alumnos = int(input("Ingrese la cantidad de alumnos a registrar (máximo 30): "))
        if cantidad_alumnos > 0 and cantidad_alumnos <= 30:
            break
        raise ValueError
    except:
        print("La cantidad no puede ser superior a 30 y debe ser un numero entero positivo.")

lista_alumnos = []

for i in range(cantidad_alumnos):
    print("----------- Datos del alumno nro ", i+1)
    alumno = {}
    alumno["nombre"] = input("Ingrese el nombre del alumno: ")
    alumno["direccion"] = input("Ingrese la direccion del alumno: ")
    alumno["telefono"] = input("Ingrese el numero de telefono del alumno: ")
    lista_alumnos.append(alumno)
    
for alumno in lista_alumnos:
    print("------------------------------------------------")
    print(alumno["nombre"])
    print("------------------------------------------------")
    print(alumno["direccion"])
    print("------------------------------------------------")
    print(alumno["telefono"])


