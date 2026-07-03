from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from . import models


def detail_view(request, id):
    if request.method == 'GET':
        person_id = get_object_or_404(models.Person, id=id)
    return render(request, 'persons/detail.html', {'pers_id': person_id})

def list_view(request):
    if request.method == 'GET':
        persons = models.Person.objects.all().order_by('-id')
        weather_records = models.Weather.objects.all().order_by('-id')
    return render(request, 'persons/list.html', {'pers': persons, 'weather_records': weather_records})


def introduction(request):
    if request.method == 'GET':
        myself= {
            'name': 'Erbol',
            'surname': 'Amanatov',
            'age': 16,
            'city': 'Bishkek',
            'school': '61-school',
            'hobby': ['football', 'swimming']

        }
    return render(request, 'myself.html', myself)
