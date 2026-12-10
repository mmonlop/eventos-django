from django.urls import path
from . import views

urlpatterns = [
    path('', views.buscar_eventos, name='eventos'),
    path('evento/nuevo',views.nuevo_evento,name='nuevo_evento'),
    path('preferencias/',views.form_preferencias,name='form_pref'),
    path('contacto/',views.contacto, name='contacto'),
    path('editar/<int:pk>',views.editar_evento, name='editar_evento'),
    path('detalle/<int:pk>',views.detalle, name='detalle'),
    path('eliminar/<int:pk>',views.eliminar, name='eliminar'),
]

# 13 quitar 4 y 5
#15 todo
#16 opcional
#17 mirar