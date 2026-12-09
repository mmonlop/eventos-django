from django.contrib import admin
from .models import Evento,Lugar, Contacto

# Register your models here.
admin.site.register(Evento)
admin.site.register(Lugar)
admin.site.register(Contacto)