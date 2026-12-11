from django import forms
from .models import JoyasPerdidas


class JoyasForm(forms.Form):

    class Meta:
         model = JoyasPerdidas
         fields = ('nombre',
                   'estado',
                   'causas',
                   'fecha')
         
    
         
    