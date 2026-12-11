from django import forms

from .models import Metal, Piedra


class PiedraForm(forms.ModelForm):
    """Formulario para crear o editar una piedra."""

    class Meta:
        model = Piedra
        fields = ['nombre', 'tipo', 'descripcion', 'activa']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'campo-input',
                    'placeholder': 'Ej. Esmeralda colombiana',
                }
            ),
            'tipo': forms.Select(attrs={'class': 'campo-input'}),
            'descripcion': forms.Textarea(
                attrs={
                    'class': 'campo-input',
                    'rows': 3,
                    'placeholder': 'Características, origen o color (opcional)',
                }
            ),
            'activa': forms.CheckboxInput(attrs={'class': 'campo-check'}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre', '').strip()
        if len(nombre) < 2:
            raise forms.ValidationError('El nombre debe tener al menos 2 caracteres.')
        return nombre


class MetalForm(forms.ModelForm):
    """Formulario para crear o editar un metal."""

    class Meta:
        model = Metal
        fields = ['nombre', 'tipo', 'descripcion', 'activo']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'campo-input',
                    'placeholder': 'Ej. Oro 18k amarillo',
                }
            ),
            'tipo': forms.Select(attrs={'class': 'campo-input'}),
            'descripcion': forms.Textarea(
                attrs={
                    'class': 'campo-input',
                    'rows': 3,
                    'placeholder': 'Pureza, aleación o acabado (opcional)',
                }
            ),
            'activo': forms.CheckboxInput(attrs={'class': 'campo-check'}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre', '').strip()
        if len(nombre) < 2:
            raise forms.ValidationError('El nombre debe tener al menos 2 caracteres.')
        return nombre
