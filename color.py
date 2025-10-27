class fabrica:
    def __init__(self, llantas, color, precio):
        self.llantas = llantas
        self.color = color
        self.precio = precio

    def mostrar_info(self):
            return f"llantas:{self.llantas},color:{self.color},precio:{self.precio}"

class moto(fabrica):
    def __init__(self, color, precio):
        super().__init__(2, color, precio)

class automovil(fabrica):
    def __init__(self, color, precio):
        super().__init__(4, color, precio)

moto1 = moto("rojo", 1500)
automovil1 = automovil("azul", 3000)

print("moto:")
print(moto1.mostrar_info())

print("automovil:")
print(automovil1.mostrar_info())