from ..models.mascota import Mascota

class GestorMascotas():
    def __init__(self):
        self.mascotas = []

    def agregar_mascotas(self, nombre, edad, especie):
        mascota = Mascota(nombre,edad,especie)
        self.mascotas.append(mascota)


    def mostrar_mascotas(self):
        return self.mascotas

    def buscar_mascota(self, nombre):
        for mascota in self.mascotas:
            if mascota.nombre == nombre:
                return mascota
        else:
            return "No existe la mascota"



