from django import forms
from .models import Evento, Contacto


# class EventoForm(forms.Form):
#     nombre = forms.CharField(max_length=100, label='Nombre:', required=True)
#     direccion = forms.CharField(max_length=100, label='Dirección: ')
#     aforo = forms.IntegerField(min_value=0, max_value=500, label='Aforo:')

#     def validar_correo(email):
#         if not email.lower().endswith("@correo.es"):
#             raise forms.ValidationError(
#                 "El correo no es valido"
#             )

#     email = forms.EmailField(label='Correo', validators=[validar_correo])
#     #fecha = forms.DateField(widget=forms.DateInput)
#     #contrasena = forms.CharField(widget=forms.PasswordInput)
#     #terminado = forms.BooleanField(required=True)
#     #gratuito = forms.RadioSelect()

#     def clean_aforo(self):
#         aforo = self.cleaned_data["aforo"]

#         if aforo < 50:
#             raise forms.ValidationError(
#                 "El aforo no puede ser menor de 50"
#             )
#         return aforo

#7.4, 7.5, 7.6, 7.7 (añadir error)

# nombre, correo electrónico, tipos de actividades favoritas, fecha preferida, 
# turno de mañana o tarde, presupuesto máximo y observaciones
class PreferenciasNavidad(forms.Form):
    TIPOS = [
        ("concierto", "Concierto"),
        ("teatro", "Teatro"),
        ("taller", "Taller"),
    ]

    TURNOS = [
        ("mañana", "Mañana"),
        ("tarde","Tarde")
    ]

    nombre = forms.CharField(max_length=100)
    correo = forms.EmailField()
    actividades_fav = forms.MultipleChoiceField(
        choices=TIPOS,
        widget=forms.CheckboxSelectMultiple,
        label='Actividades Favoritas'
    )

    fecha = forms.DateField(
        label='Fecha Preferida',
        widget=forms.DateInput(attrs={
            "type": "date",
            "class": "form-control"
        })
    )

    turno = forms.ChoiceField(choices=TURNOS)
    presupuesto_max = forms.IntegerField()
    observaciones = forms.CharField(widget=forms.Textarea)


class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = "__all__"
        #exclude = ["direccion"]
        labels = {
            "nombre": "Nombre del evento",
            "lugar": "Sitio"
        }

        widgets = {
            "descripcion": forms.Textarea(
                attrs={"rows": 4}
            ),
            "fecha": forms.DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d"
            )
        }
    def clean_precio(self):
        precio = self.cleaned_data["precio"]

        if precio < 0:
            raise forms.ValidationError(
                "El precio no puede ser negativo"
            )
        return precio


class ContactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = "__all__"
        exclude = ["fecha_creacion"]

        widgets = {
                "email": forms.EmailInput(
                attrs={"class": "form-control",}
            )
        }