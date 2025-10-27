class personas:
    def __init__(self, nombre ,apellido):
        self.nombre = nombre
        self.apellido = apellido
    
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"

class estudiante(personas):
    def __init__(self, nombre, apellido, edad, carrera):
        super().__init__(nombre, apellido)
        self.edad = edad
        self.carrera = carrera
    def mostra_carrera(self):
        return f"{self.nombre_completo()} está estudiando {self.carrera}."

estudiante1 = estudiante("karen", "nuñez", 20, "veterinaria")

print(estudiante1.mostra_carrera())
print(estudiante1.nombre_completo())
