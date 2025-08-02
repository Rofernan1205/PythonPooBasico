class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, saldo):
        if saldo > 0:
            self.__saldo = saldo
        else:
            raise  ValueError("Saldo no puede ser negativo")

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        self.saldo -= monto

    def mostrar_saldo(self):
        return f"Saldo actual : {self.saldo}"

    def __str__(self):
        return f"Cuenta({self.titular} - {self.mostrar_saldo()})"

