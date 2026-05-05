from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Alumno, Curso, Asignacion
from .serializers import (AlumnoSerializer, CursoSerializer,
                           AsignacionSerializer, AsignacionDetalleSerializer)

# ──────────────────────────────────────────
#  ALUMNOS
# ──────────────────────────────────────────
@api_view(['GET', 'POST'])
def alumno_list(request):
    if request.method == 'GET':
        data = Alumno.objects.all()
        return Response(AlumnoSerializer(data, many=True).data)

    serializer = AlumnoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def alumno_detail(request, pk):
    try:
        alumno = Alumno.objects.get(pk=pk)
    except Alumno.DoesNotExist:
        return Response({'error': 'Alumno no encontrado'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(AlumnoSerializer(alumno).data)

    if request.method == 'PUT':
        serializer = AlumnoSerializer(alumno, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    alumno.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# ──────────────────────────────────────────
#  CURSOS
# ──────────────────────────────────────────
@api_view(['GET', 'POST'])
def curso_list(request):
    if request.method == 'GET':
        data = Curso.objects.all()
        return Response(CursoSerializer(data, many=True).data)

    serializer = CursoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def curso_detail(request, pk):
    try:
        curso = Curso.objects.get(pk=pk)
    except Curso.DoesNotExist:
        return Response({'error': 'Curso no encontrado'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(CursoSerializer(curso).data)

    if request.method == 'PUT':
        serializer = CursoSerializer(curso, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    curso.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# ──────────────────────────────────────────
#  ASIGNACIONES
# ──────────────────────────────────────────
@api_view(['GET', 'POST'])
def asignacion_list(request):
    if request.method == 'GET':
        data = Asignacion.objects.all()
        return Response(AsignacionDetalleSerializer(data, many=True).data)

    serializer = AsignacionSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def asignacion_detail(request, pk):
    try:
        asignacion = Asignacion.objects.get(pk=pk)
    except Asignacion.DoesNotExist:
        return Response({'error': 'Asignacion no encontrada'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(AsignacionDetalleSerializer(asignacion).data)

    if request.method == 'PUT':
        serializer = AsignacionSerializer(asignacion, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    asignacion.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)