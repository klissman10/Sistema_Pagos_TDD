class ProcesadorPago:

    IMPUESTO = 0.18
    MONTO_MINIMO = 10
    LIMITE_DIARIO = 5000

    def calcular_impuesto(self, monto):
        return monto * self.IMPUESTO

    def validar_pago(self, monto):
        return self.MONTO_MINIMO <= monto <= self.LIMITE_DIARIO

    def procesar_reembolso(self, monto):
        return f"Reembolso de S/.{monto} procesado"