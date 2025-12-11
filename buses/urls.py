from rest_framework.routers import DefaultRouter
from django.urls import path, include
from . import views

router = DefaultRouter()
router.register(r'buses', views.BusViewSet)
router.register(r'routes', views.RouteViewSet)
router.register(r'drivers', views.DriverViewSet)
router.register(r'schedules', views.ScheduleViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('', views.index, name='index'),
    path('bus/create/', views.create_bus, name='create_bus'),
    path('bus/<int:bus_id>/update/', views.update_bus, name='update_bus'),
    path('bus/<int:bus_id>/delete/', views.delete_bus, name='delete_bus'),
    path('bus/<int:bus_id>/get/', views.get_bus, name='get_bus'),
]
