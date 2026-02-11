from models.operation_result import OperationResult

class Grupo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.estudiantes = []

    def agregar_estudiante(self, estudiante):
        self.estudiantes.append(estudiante)
        return OperationResult("Estudiante ha sido agregado correctamente", True)

    def mostrar_calificaciones(self):
        listado = [e.mostrar_datos() for e in self.estudiantes]
        return OperationResult("Se ha generado el listado", True, listado)

    def porcentaje_aprobados(self):
        if not self.estudiantes:
            return 0
        aprobados = sum(e.esta_aprobado() for e in self.estudiantes)
        return (aprobados / len(self.estudiantes)) * 100
