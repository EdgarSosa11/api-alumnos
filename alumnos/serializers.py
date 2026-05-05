from rest_framework import serializers
from .models import Alumno, Curso, Asignacion

class AlumnoSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Alumno
        fields = '__all__'


class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Curso
        fields = '__all__'


class AsignacionSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Asignacion
        fields = '__all__'


# Serializer detallado para ver los datos completos al consultar
class AsignacionDetalleSerializer(serializers.ModelSerializer):
    alumno_info = AlumnoSerializer(source='Alumno', read_only=True)
    curso_info  = CursoSerializer(source='Curso',   read_only=True)

    class Meta:
        model  = Asignacion
        fields = '__all__'