from ..models.cuentaBancaria import CuentaBancaria
class GestorCuentas:
    def __init__(self):
        self.cuentas = []

    def agregar_cuenta(self, titular, saldo):
        cuentaBancaria = CuentaBancaria(titular, saldo)
        self.cuentas.append(cuentaBancaria)


    def mostrar_cuentas(self):
        return self.cuentas

    def buscar_cuenta(self,titular):
        for cuenta in self.cuentas:
            if cuenta.titular == titular:
                return cuenta
        else:
            return "No existe cuenta"
