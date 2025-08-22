from django import forms
from .models import vuelo

class formularioVuelo(forms.ModelForm):
    class Meta:
        model = vuelo
        fields = ['nombre', 'tipo', 'precio']
