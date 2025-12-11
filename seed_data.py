import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'terminal.settings')
django.setup()

from buses.models import Driver, Route, Bus, Schedule
from datetime import datetime, timedelta

# Crear conductores
driver1, _ = Driver.objects.get_or_create(
    licencia='LIC001',
    defaults={'nombre': 'Juan Pérez', 'telefono': '1234567890'}
)
driver2, _ = Driver.objects.get_or_create(
    licencia='LIC002',
    defaults={'nombre': 'María García', 'telefono': '0987654321'}
)

# Crear rutas
route1, _ = Route.objects.get_or_create(
    codigo='R001',
    defaults={'origen': 'Terminal Centro', 'destino': 'Aeropuerto', 'duracion_min': 45}
)
route2, _ = Route.objects.get_or_create(
    codigo='R002',
    defaults={'origen': 'Terminal Centro', 'destino': 'Puerto', 'duracion_min': 30}
)

# Crear buses
bus1, _ = Bus.objects.get_or_create(
    placa='ABC123',
    defaults={
        'capacidad': 40,
        'modelo': 'Mercedes Benz 2023',
        'driver': driver1,
        'ruta': route1
    }
)
bus2, _ = Bus.objects.get_or_create(
    placa='XYZ789',
    defaults={
        'capacidad': 45,
        'modelo': 'Volvo 2022',
        'driver': driver2,
        'ruta': route2
    }
)

# Crear horarios
now = datetime.now()
Schedule.objects.get_or_create(
    bus=bus1,
    fecha_salida=now + timedelta(hours=2),
    defaults={'fecha_llegada': now + timedelta(hours=3), 'activo': True}
)
Schedule.objects.get_or_create(
    bus=bus2,
    fecha_salida=now + timedelta(hours=4),
    defaults={'fecha_llegada': now + timedelta(hours=5), 'activo': True}
)

print("✓ Datos de prueba creados exitosamente")
