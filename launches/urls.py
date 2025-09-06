from django.urls import path
from . import views

urlpatterns = [
    path('api/launches/', views.launch_list, name='launch_list'),
    path('api/launches/exitosos/',views.lanzamiento_exitoso,name='lanzamiento_exitoso'),
]
