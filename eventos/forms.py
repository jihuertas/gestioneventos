from django import forms
from .models import Lugar, Evento, Contacto

# class EventoForm(forms.Form):
#     nombre = forms.CharField(max_length=200, label='Nombre:', required=True)
#     direccion = forms.CharField(max_length=100, label='Dirección: ')
#     aforo = forms.IntegerField(min_value=0, max_value=500, label='Aforo:')
#     disponible = forms.BooleanField(required=False)

#     def clean_aforo(self):
#         aforo = self.cleaned_data["aforo"]
#         if aforo <50:
#             raise forms.ValidationError(
#                 "El aforo no puede ser menor de 50."
#             )
        
#         if aforo>100:
#             raise forms.ValidationError("No puede ser mayor de 100")
#         return aforo

class EventoForm (forms.ModelForm):
    disponible = forms.BooleanField()
    class Meta:
        model = Evento
        fields = '__all__'
        labels = {'direccion':'Dirección del evento:'}
        widgets = {'direccion':forms.Textarea(attrs={"rows": 4}),
                  'fecha':forms.DateInput(attrs={"type": "date"},format="%Y-%m-%d"),
                  "nombre": forms.TextInput(
                attrs={"placeholder": "Nombre del evento"}
            )
                }

    def clean_precio(self):
        precio = self.cleaned_data["precio"]

        if precio < 0:
            raise forms.ValidationError("El precio no puede ser negativo.")

        return precio

class ContactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = '__all__'
        exclude = ['fecha_creacion', 'usuario_creacion']