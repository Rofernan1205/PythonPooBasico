class Mascota:

    cantidad_mascota = 0

    def __init__(self, nombre, edad, especie):
        self.nombre = nombre
        self.__edad = edad
        self.especie = especie
        Mascota.cantidad_mascota +=1

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, edad):
        if edad > 0:
            self.__edad = edad
        else:
            raise ValueError("Edad no puede ser negativo")

    def presentarse(self):
        return f"Hola soy {self.nombre}, un {self.especie} de {self.__edad}"

    def cumplir_anios(self):
        self.edad +=1

    @classmethod
    def cantidad_mascotas(cls):
        return f"Cantidad de mascotas {cls.cantidad_mascota}"

    def __str__(self):
        return f"Mascota({self.nombre} - {self.edad} - {self.especie})"



