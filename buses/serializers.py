from rest_framework import serializers
from .models import Bus, Route, Driver, Schedule

class DriverSerializer(serializers.ModelSerializer):
    class Meta: model = Driver; fields='__all__'

class RouteSerializer(serializers.ModelSerializer):
    class Meta: model = Route; fields='__all__'

class BusSerializer(serializers.ModelSerializer):
    driver = DriverSerializer(read_only=True)
    ruta = RouteSerializer(read_only=True)
    class Meta: model = Bus; fields='__all__'

class ScheduleSerializer(serializers.ModelSerializer):
    bus = BusSerializer(read_only=True)
    class Meta: model = Schedule; fields='__all__'
