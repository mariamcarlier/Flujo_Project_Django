from django import forms

from .models import JoyasPerdidas


class JoyasForm(forms.ModelForm):
    class Meta:
        model = JoyasPerdidas
        fields = [
            'nombre',
            'estado',
            'motivo',
            'causas',
            'encargado',
            'sede',
            'fecha',
        ]
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),  # Muestra selector de calendario
        }