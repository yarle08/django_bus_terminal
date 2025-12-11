from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from rest_framework import viewsets
from .models import Bus, Route, Driver, Schedule
from .serializers import BusSerializer, RouteSerializer, DriverSerializer, ScheduleSerializer

class BusViewSet(viewsets.ModelViewSet):
    queryset = Bus.objects.all()
    serializer_class = BusSerializer

class RouteViewSet(viewsets.ModelViewSet):
    queryset = Route.objects.all()
    serializer_class = RouteSerializer

class DriverViewSet(viewsets.ModelViewSet):
    queryset = Driver.objects.all()
    serializer_class = DriverSerializer

class ScheduleViewSet(viewsets.ModelViewSet):
    queryset = Schedule.objects.all()
    serializer_class = ScheduleSerializer

def index(request):
    buses = Bus.objects.select_related('driver','ruta').all()
    drivers = Driver.objects.all()
    routes = Route.objects.all()
    return render(request, 'buses/index.html', {
        'buses': buses,
        'drivers': drivers,
        'routes': routes
    })

@require_http_methods(["POST"])
def create_bus(request):
    placa = request.POST.get('placa')
    capacidad = request.POST.get('capacidad', 40)
    modelo = request.POST.get('modelo')
    driver_id = request.POST.get('driver')
    route_id = request.POST.get('route')
    
    if not placa:
        return JsonResponse({'error': 'Placa requerida'}, status=400)
    
    try:
        driver = Driver.objects.get(id=driver_id) if driver_id else None
        route = Route.objects.get(id=route_id) if route_id else None
        
        bus = Bus.objects.create(
            placa=placa,
            capacidad=capacidad,
            modelo=modelo,
            driver=driver,
            ruta=route
        )
        return redirect('index')
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@require_http_methods(["POST"])
def update_bus(request, bus_id):
    bus = get_object_or_404(Bus, id=bus_id)
    
    bus.capacidad = request.POST.get('capacidad', bus.capacidad)
    bus.modelo = request.POST.get('modelo', bus.modelo)
    
    driver_id = request.POST.get('driver')
    route_id = request.POST.get('route')
    
    if driver_id:
        bus.driver = Driver.objects.get(id=driver_id)
    if route_id:
        bus.ruta = Route.objects.get(id=route_id)
    
    bus.save()
    return redirect('index')

@require_http_methods(["POST"])
def delete_bus(request, bus_id):
    bus = get_object_or_404(Bus, id=bus_id)
    bus.delete()
    return redirect('index')

def get_bus(request, bus_id):
    bus = get_object_or_404(Bus, id=bus_id)
    return JsonResponse({
        'id': bus.id,
        'placa': bus.placa,
        'capacidad': bus.capacidad,
        'modelo': bus.modelo,
        'driver_id': bus.driver_id,
        'route_id': bus.ruta_id
    })
