import time

class Animal:
    def __init__(self, name, species):
        self.name = name
        self.type = species
        self.id = id(self)
        self.arrived = time.strftime("%d/%m/%Y")

def main():
    fido = Animal("Fido", "cat")
    print(fido.name, fido.type, fido.id, fido.arrived)

main()
