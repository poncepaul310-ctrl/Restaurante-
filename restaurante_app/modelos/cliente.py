class Cliente:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_info(self):
        return f"Cliente: {self.nombre} | Edad: {self.edad}"

    def __str__(self):
        return self.mostrar_info()