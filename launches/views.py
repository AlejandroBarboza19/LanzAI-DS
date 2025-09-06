from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from .models import Launch


# esto es un endpoint para listar todos los lanzamientos
def launch_list(request):
    # Tomamos todos los lanzamientos
    launches = Launch.objects.all()
    
    # Convertimos a lista de diccionarios
    data = []
    for launch in launches:
        data.append({
            "name": launch.name,
            "date_utc": launch.date_utc,
            "success": launch.success,
            "details": launch.details,
        })
    
    return JsonResponse(data, safe=False)

# esto es un endpoint adicional para filtrar lanzamientos exitosos
def lanzamiento_exitoso(request):
    exitoso = Launch.objects.filter(success=True) 
    
    exitosos_data = []
    
    for launch in exitoso:
          exitosos_data.append({
            "name": launch.name,
            "date_utc": launch.date_utc,
            "success": launch.success,
            "details": launch.details,
        })
          
    return JsonResponse(exitosos_data, safe=False)


