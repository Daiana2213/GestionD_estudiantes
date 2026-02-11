from models.estudiante import EstudiantePresencial, EstudianteDistancia
from models.grupo import Grupo

def main():
    grupo = Grupo("Programación II - Grupo A")

    while True:
        print("\n--- MENÚ ---")
        print("1. Agregar al estudiante")
        print("2. Registrar notas")
        print("3. Ver las calificaciones")
        print("4. Ver el porcentaje de los estudiantes aprobados")
        print("5. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            nombre = input("Nombre del estudiante: ")
            tipo = input("Tipo (P = Presencial, D = Distancia): ").upper()

            if tipo == "P":
                estudiante = EstudiantePresencial(nombre)
            elif tipo == "D":
                estudiante = EstudianteDistancia(nombre)
            else:
                print("Tipo inválido")
                continue

            print(grupo.agregar_estudiante(estudiante).message)

        elif opcion == "2":
            for i, e in enumerate(grupo.estudiantes):
                print(f"{i + 1}. {e._nombre}")

            indice = int(input("Seleccione al estudiante: ")) - 1
            nota = float(input("Ingrese la nota: "))
            grupo.estudiantes[indice].agregar_nota(nota)
            print("La nota ha sido registrada correctamente")

        elif opcion == "3":
            resultado = grupo.mostrar_calificaciones()
            for linea in resultado.data:
                print(linea)

        elif opcion == "4":
            print(f"El porcentaje de aprobado es: {grupo.porcentaje_aprobados():.2f}")

        elif opcion == "5":
            break

        else:
            print("Opcion invalida")

if __name__ == "__main__":
    main()
