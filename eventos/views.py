from django.shortcuts import render,redirect
from eventos.models import Evento
from .forms import EventoForm,PreferenciasNavidad,ContactoForm
from django.contrib import messages
from django.utils import timezone
from django.shortcuts import get_object_or_404


# Create your views here.
def buscar_eventos(request):

    eventos = Evento.objects.all().order_by('nombre')
    nombre = request.GET.get("nombre", "")

    if nombre:
        eventos = eventos.filter(nombre__icontains=nombre)

    return render(request ,"principal.html", {'eventos':eventos, 'nombre':nombre})


def nuevo_evento(request):
    # mensaje = ""

    # if request.method == 'POST':
    #     nombre = request.POST.get('nombre', '')
    #     direccion = request.POST.get('direccion','')
    #     aforo = request.POST.get('aforo','')

    #     evento = Evento.objects.create(nombre=nombre,direccion=direccion,aforo=aforo)

    #     mensaje = f"Evento {evento} insertado correctamente en la base de datos"
       

    # return render(request,'nuevo_evento.html', {'mensaje': mensaje})


    if request.method == 'POST':
        formulario = EventoForm(request.POST)

        if formulario.is_valid():
            nombre = formulario.cleaned_data["nombre"]
            direccion = formulario.cleaned_data["direccion"]
            aforo = formulario.cleaned_data["aforo"]

            evento = Evento.objects.create(nombre=nombre,direccion=direccion,aforo=aforo)  
            messages.success(request,"Evento registrado correctamente")

            return redirect('eventos')
    else:
        formulario = EventoForm()
        
    return render(request, 'evento_form.html',{'formulario':formulario, 'action':'Crear'})


def form_preferencias(request):
    formulario = PreferenciasNavidad()
    return render(request, 'formPreferencias.html', {'formulario':formulario})

def contacto(request):
    if request.method == "POST":
        formulario = ContactoForm(request.POST)
        if formulario.is_valid():

            evento = formulario.save(commit=False)
            evento.fecha_creacion = timezone.now()
            evento.save()
            
            messages.success(request, "Mensaje enviado")
            return redirect('eventos')
    else:
        formulario = ContactoForm()

    return render(request, 'contacto.html', {'formulario': formulario})

def editar_evento(request,pk):
    evento = get_object_or_404(Evento,pk=pk)


    if request.method == "POST":
        formulario = EventoForm(request.POST, instance=evento)

        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Mensaje enviado")
            return redirect('eventos')
    else:
        formulario = EventoForm(instance=evento)

    return render(request, 'evento_form.html', {'formulario':formulario, 'action':'Editar'})


def detalle(request, pk):
    evento = get_object_or_404(Evento,pk=pk)
    formulario = EventoForm(request.GET,instance=evento)

    return render(request, 'evento_form.html',{'formulario':formulario, 'action':'detalle'})

def eliminar(request,pk):
    evento = get_object_or_404(Evento,pk=pk)

    if request.method == "POST":
        evento.delete()
        return redirect('eventos')

    return render(request,'confirmar_elimi.html',{'evento':evento})