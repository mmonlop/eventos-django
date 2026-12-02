from django.shortcuts import render,redirect
from eventos.models import Evento

# Create your views here.

def lista_eventos(request):
    eventos = Evento.objects.all()
    return render(request, 'principal.html', {'eventos':eventos})


def buscar_eventos(request):

    nombre = request.GET.get("nombre", " ")

    eventos = Evento.objects.all().order_by('nombre')

    if nombre:
        eventos = eventos.filter(nombre__icontains=nombre)

    contexto = {
        "eventos": eventos,
        "nombre": nombre,
    }

    return render(request ,"principal.html", {'eventos':eventos, 'nombre':nombre})


def nuevo_evento(request):

    if request.method == 'POST':

        mensaje = "Evento Creado"

        nombre = request.POST.get("nombre", "")
        direccion = request.POST.get("direccion", "")
        aforo = request.POST.get("aforo", "")

        print(f"Nombre: "+ nombre + " Direccion: "+ direccion + " Aforo: "+aforo)

        Evento.objects.create(nombre=nombre,direccion=direccion,aforo=aforo)

    return render(request, 'nuevo_evento.html', {'mensaje': mensaje})