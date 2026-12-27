"""Cuenta de ahorros mínima para practicar con ramas y pull requests."""


def depositar(saldo, monto):
    if monto <= 0:
        raise ValueError("El monto debe ser mayor que cero")
    return saldo + monto


def retirar(saldo, monto):
    if monto > saldo:
        raise ValueError("Saldo insuficiente")
    return saldo - monto
