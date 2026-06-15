class Estudiante:
    def __init__(self, nombre, apellidos, edad, numeroControl, materia):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.numeroControl = numeroControl
        self.materia = materia
        self.calificaciones = []

    def agregar_calificacion(self, calificacion, materia):
        self.calificaciones.append(calificacion)
        print(f"Calificación de {materia} {calificacion} agregada al alumno {self.nombre}.")

    def promedio(self):
        if len(self.calificaciones) == 0:
            return "No hay calificaciones registradas."
        return sum(self.calificaciones) / len(self.calificaciones)

    def mostrar_info(self):
        print(f"Estudiante: {self.nombre} {self.apellidos}")
        print(f"Edad: {self.edad}")
        print(f"Número de Control: {self.numeroControl}")
        print(f"Materia: {self.materia}")
        print(f"Calificaciones: {self.calificaciones}")
        print(f"Promedio final de {self.materia}: {self.promedio()}")

# Crear objeto
alumno = Estudiante("Fer", "Rosales", 22, "232400044", "Ingles")

alumno.agregar_calificacion(90, "Ingles")
alumno.agregar_calificacion(85, "Ingles")
alumno.agregar_calificacion(95, "Ingles")

alumno.mostrar_info()