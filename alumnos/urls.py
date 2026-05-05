from django.urls import path
from . import views

urlpatterns = [
    # Alumnos
    path('alumnos/',        views.alumno_list,   name='alumno-list'),
    path('alumnos/<int:pk>/', views.alumno_detail, name='alumno-detail'),
    # Cursos
    path('cursos/',         views.curso_list,    name='curso-list'),
    path('cursos/<int:pk>/', views.curso_detail,  name='curso-detail'),
    # Asignaciones
    path('asignaciones/',         views.asignacion_list,   name='asignacion-list'),
    path('asignaciones/<int:pk>/', views.asignacion_detail, name='asignacion-detail'),
]