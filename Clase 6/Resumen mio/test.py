class celular:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.bateria = 100

    def usar(self):
        self.bateria -= 10

    def cargar(self):
        self.bateria += 10

celular1 = celular("Samsung", "Galaxy S21")

celular1.usar()
celular1.usar()

celular1.cargar()

print(celular1.marca)    # Output: Samsung
print(celular1.modelo)   # Output: Galaxy S21
print(celular1.bateria)  # Output: 80