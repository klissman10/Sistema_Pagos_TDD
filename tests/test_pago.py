import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pagos.procesador_pago import ProcesadorPago

def test_calcular_impuesto():
    pago = ProcesadorPago()
    assert pago.calcular_impuesto(100) == 18
    
def test_monto_minimo():
    pago = ProcesadorPago()
    assert pago.validar_pago(5) == False

def test_limite_diario():
    pago = ProcesadorPago()
    assert pago.validar_pago(6000) == False

def test_reembolso():
    pago = ProcesadorPago()
    assert pago.procesar_reembolso(200) == "Reembolso de S/.200 procesado"