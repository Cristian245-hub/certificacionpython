from datetime import datetime, timedelta

ahora = datetime.now()

hora_apagado = ahora.replace(hour=22, minute=0, second=0, microsecond=0)

if hora_apagado <= ahora:
    hora_apagado += timedelta(days=1)

segundos = int((hora_apagado - ahora).total_seconds())

horas = segundos // 3600
minutos = (segundos % 3600) // 60
segundos = segundos % 60

print("Tiempo restante para las 10:00 PM:")
print("Horas:", horas)
print("Minutos:", minutos)
print("Segundos:", segundos)