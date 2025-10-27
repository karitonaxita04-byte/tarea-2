class marino:
    def hablar (self):
        return "hola, soy un animal marino!"
    
class pulpo:
    def __init__(self, mensaje=None):
        self.mensaje = mensaje
    def hablar (self):
        return "hola, soy un pulpo!"

class foca:
    def hablar (self):
        return "hola, soy una foca amigable!"
    
def hablar(self):
    return self.hablar()

marino = marino()
pulpo = pulpo("hola soy un pulpo")
foca = foca()

print(marino.hablar())
print(pulpo.hablar())
print(foca.hablar())

self = marino
print(hablar(self))





