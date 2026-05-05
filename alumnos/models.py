from django.db import models

class Alumno(models.Model):
    AlumnoId  = models.AutoField(primary_key=True)
    Nombre    = models.CharField(max_length=100)
    Apellido  = models.CharField(max_length=100)
    Edad      = models.IntegerField()
    Genero    = models.CharField(max_length=25)
    Correo    = models.CharField(max_length=100)
    Telefono  = models.CharField(max_length=15)
    FechaMod  = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'Alumno'

    def __str__(self):
        return f"{self.Nombre} {self.Apellido}"


class Curso(models.Model):
    CursoId     = models.AutoField(primary_key=True)
    Nombre      = models.CharField(max_length=100)
    Descripcion = models.CharField(max_length=300)
    FechaMod    = models.DateTimeField(auto_now=True)
    Activo      = models.BooleanField(default=True)

    class Meta:
        db_table = 'Curso'

    def __str__(self):
        return self.Nombre


class Asignacion(models.Model):
    AsignacionId = models.AutoField(primary_key=True)
    Comentarios  = models.CharField(max_length=300)
    FechaMod     = models.DateTimeField(auto_now=True)
    Activo       = models.BooleanField(default=True)
    Alumno       = models.ForeignKey(Alumno, on_delete=models.CASCADE, db_column='AlumnoId')
    Curso        = models.ForeignKey(Curso,  on_delete=models.CASCADE, db_column='CursoId')

    class Meta:
        db_table = 'Asignacion'

    def __str__(self):
        return f"Asignacion {self.AsignacionId}"