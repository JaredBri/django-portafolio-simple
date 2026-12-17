from django import forms

from .models import Mensaje


class ContactoForm(forms.ModelForm):
    # Campo trampa: una persona no lo ve, pero los bots suelen rellenarlo
    sitio_web = forms.CharField(required=False)

    class Meta:
        model = Mensaje
        fields = ['nombre', 'email', 'asunto', 'mensaje']

    def clean_mensaje(self):
        mensaje = self.cleaned_data['mensaje']
        if len(mensaje) < 10:
            raise forms.ValidationError('Escribe al menos 10 caracteres.')
        return mensaje
