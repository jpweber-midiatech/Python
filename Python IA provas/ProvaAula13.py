class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self._titular = titular      
        self._saldo = saldo_inicial 

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
        else:
            print("Valor de depósito inválido.")

    def sacar(self, valor):
        if valor <= 0:
            print("Valor de saque inválido.")
        elif valor <= self._saldo:
            self._saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
        else:
            print("Saldo insuficiente.")

    def exibir_saldo(self):
        print(f"Titular: {self._titular}")
        print(f"Saldo atual: R$ {self._saldo:.2f}")

conta = ContaBancaria("Julia", 500)

conta.exibir_saldo()
conta.depositar(200)
conta.sacar(100)
conta.exibir_saldo()

