def venta_neta(producto1, producto2, producto3):
    venta = producto1 + producto2 + producto3
    return venta

def calcular_iva(venta):
    iva = venta * 0.16
    return iva

def compra_total(venta, iva):
    total = venta + iva
    print(f"Venta neta: ${venta}")
    print(f"IVA: ${iva}")
    print(f"Compra total: ${total}")

producto1 = 100
producto2 = 200
producto3 = 300

venta = venta_neta(producto1, producto2, producto3)
iva = calcular_iva(venta)
compra_total(venta, iva)