import os
import django
import random
from datetime import datetime, timedelta

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'carrera_web.settings')  # Ajusta si tu settings.py tiene otro nombre
django.setup()

from inscripciones.models import Inscrito  # Ajusta según tu app

# Datos de ejemplo
nombres = [
    "Juan Pérez", "Ana López", "Carlos Ruiz", "Maria Gómez", "Luis Fernández",
    "Sofía Hernández", "Miguel Torres", "Lucía Ramírez", "Jorge Martínez", "Isabel Díaz"
]
tallas = ["S", "M", "L", "XL"]
emails = ["test1@example.com", "test2@example.com", "test3@example.com", "test4@example.com"]

# Crear 30 registros
registros = []
for i in range(30):
    nombre = random.choice(nombres) + f" {i+1}"  # Para hacer nombres únicos
    talla = random.choice(tallas)
    email = f"user{i+1}@example.com"  # Emails únicos
    pago_confirmado = random.choice([True, False])
    fecha_registro = datetime.now() - timedelta(days=random.randint(0, 30))
    
    registro = Inscrito(
        nombre=nombre,
        talla=talla,
        email=email,
        pago_confirmado=pago_confirmado,
        fecha_registro=fecha_registro
    )
    registros.append(registro)

# Guardar todos los registros en la base de datos
Inscrito.objects.bulk_create(registros)

print("Se insertaron 30 registros de prueba exitosamente.")
