

# Create your views here.
from django.shortcuts import render, redirect


# In-memory data storage
vehicles = [
{'id': 1, 'owner': 'Amrit', 'vehicle_no': 'BR01AB1234', 'slot': 'A1'},
{'id': 2, 'owner': 'Ravi', 'vehicle_no': 'BR02XY5678', 'slot': 'B2'},
]


violations = [
{'id': 1, 'vehicle_no': 'BR09CC9000', 'issue': 'Unauthorized Parking'},
]


def index(request):
    return render(request, 'index.html')


def vehicle_list(request):
    return render(request, 'vehicle_list.html', {'vehicles': vehicles})


def add_vehicle(request):
    if request.method == 'POST':
        owner = request.POST.get('owner')
        vehicle_no = request.POST.get('vehicle_no')
        slot = request.POST.get('slot')
        vehicles.append({'id': len(vehicles)+1, 'owner': owner, 'vehicle_no': vehicle_no, 'slot': slot})
        return redirect('vehicle_list')
    return render(request, 'add_vehicle.html')


def violation_list(request):
    return render(request, 'violation_list.html', {'violations': violations})