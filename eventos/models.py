from django.db import models

# Create your models here.
class Lugar(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre
    
class Evento(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    aforo = models.PositiveIntegerField()
    lugar = models.ForeignKey(Lugar, on_delete=models.CASCADE,related_name="eventos",blank=True,null=True)
    fecha = models.DateField(blank=True, null=True)
    precio = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return self.nombre

class Contacto(models.Model):
    asunto = models.CharField(max_length=100,null=True)
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    telefono = models.CharField(max_length=11)
    mensaje = models.TextField()
    fecha_creacion = models.DateField(null=True)
    #usuario = models.ForeignKey('auth.User',on_delete=models.CASCADE,null=True)

    def __str__(self):
        return f"{self.nombre} - {self.email}"