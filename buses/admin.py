from django.contrib import admin
from .models import Bus, Route, Driver, Schedule

@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display=('placa','modelo','capacidad','driver','ruta')

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display=('codigo','origen','destino','duracion_min')

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display=('nombre','licencia','telefono')

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display=('bus','fecha_salida','fecha_llegada','activo')
