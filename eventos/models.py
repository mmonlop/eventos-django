from django.db import models

# Create your models here.
class Lugar(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre
    
class Evento(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=100)
    aforo = models.PositiveIntegerField()
    lugar = models.ForeignKey(Lugar, on_delete=models.CASCADE,related_name="eventos",blank=True,null=True)

    def __str__(self):
        return self.nombre