from django.db import models

class Driver(models.Model):
    nombre = models.CharField(max_length=120)
    licencia = models.CharField(max_length=40, unique=True)
    telefono = models.CharField(max_length=20, blank=True)
    def __str__(self): return self.nombre

class Route(models.Model):
    codigo = models.CharField(max_length=20, unique=True)
    origen = models.CharField(max_length=120)
    destino = models.CharField(max_length=120)
    duracion_min = models.PositiveIntegerField()
    def __str__(self): return f"{self.codigo} - {self.origen} → {self.destino}"

class Bus(models.Model):
    placa = models.CharField(max_length=20, unique=True)
    capacidad = models.PositiveIntegerField(default=40)
    modelo = models.CharField(max_length=80, blank=True)
    driver = models.ForeignKey(Driver, null=True, blank=True, on_delete=models.SET_NULL)
    ruta = models.ForeignKey(Route, null=True, blank=True, on_delete=models.SET_NULL)
    def __str__(self): return self.placa

class Schedule(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    fecha_salida = models.DateTimeField()
    fecha_llegada = models.DateTimeField()
    activo = models.BooleanField(default=True)
    class Meta: ordering=['fecha_salida']
    def __str__(self): return f"{self.bus} - {self.fecha_salida}"
