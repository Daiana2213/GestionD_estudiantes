class Estudiante:
    def __init__(self, nombre):
        self._nombre = nombre
        self._notas = []

    def agregar_nota(self, nota):
        self._notas.append(nota)

    def calcular_nota_final(self):
        if not self._notas:
            return 0
        return sum(self._notas) / len(self._notas)

    def esta_aprobado(self):
        return self.calcular_nota_final() >= 70

    def mostrar_datos(self):
        return f"Estudiante: {self._nombre} - Nota final: {self.calcular_nota_final():.2f}"


class EstudiantePresencial(Estudiante):
    def mostrar_datos(self):
        return f"[Presencial] {super().mostrar_datos()}"


class EstudianteDistancia(Estudiante):
    def calcular_nota_final(self):
        return super().calcular_nota_final() * 0.95

    def mostrar_datos(self):
        return f"[Distancia] {super().mostrar_datos()}"
