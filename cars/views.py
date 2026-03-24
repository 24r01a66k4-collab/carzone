
from django.shortcuts import render, get_object_or_404
from .models import Car

def home(request):
    cars = Car.objects.all().order_by('-created_date')
    return render(request, 'cars/home.html', {'cars': cars})

def car_detail(request, id):
    car = get_object_or_404(Car, id=id)
    return render(request, 'cars/car_detail.html', {'car': car})

def search(request):
    cars = Car.objects.all()

    if 'keyword' in request.GET:
        keyword = request.GET['keyword']
        if keyword:
            cars = cars.filter(description__icontains=keyword)

    if 'city' in request.GET:
        city = request.GET['city']
        if city:
            cars = cars.filter(city__iexact=city)

    return render(request, 'cars/search.html', {'cars': cars})
# Create your views here.
