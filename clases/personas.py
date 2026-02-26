
class Persona(object):
    
    def __init__(self):
        self.Nombre = ""
        self.Apellidos = ""
        
    def leerDatospersonas(self):
        self.nombre = input("Nombre:")
        self.apellidos = input("Apellidos:")
        
    def mostrarDatosperonas(self):
            print(self.nombre,self.apellidos)