from datetime import datetime, timedelta

ahora = datetime(2026, 11, 22, 7, 14, 3)
hora_apagado = ahora.replace(hour=22, minute=0, second=0, microsecond=0)

if hora_apagado <= ahora:
    hora_apagado += timedelta(days=1)

segundos = int((hora_apagado - ahora).total_seconds())
print(f"Faltan {segundos} segundos para el apagado.")