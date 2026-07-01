from django.shortcuts import render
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
