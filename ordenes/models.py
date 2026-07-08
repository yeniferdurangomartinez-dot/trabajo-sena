from django.db import models




class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    documento = models.CharField(max_length=20)
    telefono = models.CharField(max_length=15)
    contrasena = models.CharField(max_length=255)
    rol = models.CharField(max_length=20)
    activo = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)