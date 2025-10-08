from django.urls import path
from . import views


urlpatterns = [
path('', views.index, name='index'),
path('vehicles/', views.vehicle_list, name='vehicle_list'),
path('add/', views.add_vehicle, name='add_vehicle'),
path('violations/', views.violation_list, name='violation_list'),
]