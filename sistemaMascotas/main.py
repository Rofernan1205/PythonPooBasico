from app.models.mascota import  Mascota
from app.services.gestorMascotas import GestorMascotas

# instanciar GestorMascotas
gestor = GestorMascotas()
lista = [
    {"nombre":"Billie","edad":2,"especie":"cairn"},
    {"nombre":"Bruce","edad":1,"especie":"ovejero"},
    {"nombre":"Bobby","edad":4,"especie":"beagle"},
    {"nombre":"Molly","edad":3,"especie":"jack russell"}
]
# Agregar mascotas
for mascota in lista:
    gestor.agregar_mascotas(mascota["nombre"], mascota["edad"], mascota["especie"])

#Mostrar mascotas
for mascota in gestor.mostrar_mascotas():
    mascota.cumplir_anios()
    print(mascota.presentarse())

#Buscar mascotas
resultado = gestor.buscar_mascota("Bruce")
print(resultado)

print(Mascota.cantidad_mascotas())


