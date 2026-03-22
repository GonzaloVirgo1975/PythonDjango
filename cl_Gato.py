class Gato:
    especie = "Felinos" # Atributo de clase
    sonido= "Miau"
    def __init__(self, nombre, edad):
        self.nombre = nombre # Atributo de instancia
        self.edad = edad # Atributo de instancia

    def miau(self, nombre: str):
        print(f"{self.nombre} esta maullando")

# Creando un objeto de la clase Cat

Cat1 = Gato("Shiri", 3)

print(Cat1.nombre)
print(Cat1.especie)
Cat1.miau()
