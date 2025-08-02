from app.models.cuentaBancaria import CuentaBancaria
from app.services.gestorCuentas import GestorCuentas

# instancia
gestorCuentas =  GestorCuentas()
lista_cuentas = [
    {"titular": "Rodrigo", "saldo": 200},
    {"titular": "Fernando", "saldo": 50},
    {"titular": "Sandro", "saldo": 100},
]

for cuenta in lista_cuentas:
    gestorCuentas.agregar_cuenta(cuenta["titular"], cuenta["saldo"])

for cuenta in gestorCuentas.mostrar_cuentas():
    print(cuenta)

cuenta = gestorCuentas.buscar_cuenta("Rodrigo")
cuenta.depositar(100)



cuenta1 = gestorCuentas.buscar_cuenta("Sandro")
cuenta1.retirar(20)

for cuenta in gestorCuentas.mostrar_cuentas():
    print(cuenta)
