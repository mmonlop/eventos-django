from django.urls import path
from . import views

urlpatterns = [
    path('', views.buscar_eventos, name='eventos'),
    path('evento/nuevo',views.nuevo_evento,name='nuevo_evento'),
    path('preferencias/',views.form_preferencias,name='form_pref'),
    path('contacto/',views.contacto, name='contacto')
]