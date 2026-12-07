from django import forms

from .models import Coleccion, Producto


class ProductoForm(forms.ModelForm):
    """Formulario para crear un nuevo anillo o joya del catálogo."""

    class Meta:
        model = Producto
        fields = [
            'coleccion',
            'nombre',
            'descripcion',
            'precio',
            'imagen_url',
            'activo',
        ]
        widgets = {
            'coleccion': forms.Select(attrs={'class': 'campo-input'}),
            'nombre': forms.TextInput(
                attrs={
                    'class': 'campo-input',
                    'placeholder': 'Ej. Anillo Solitario Oro 18k',
                }
            ),
            'descripcion': forms.Textarea(
                attrs={
                    'class': 'campo-input',
                    'rows': 4,
                    'placeholder': 'Describe el material, acabado y detalles de la pieza...',
                }
            ),
            'precio': forms.NumberInput(
                attrs={
                    'class': 'campo-input',
                    'step': '0.01',
                    'min': '0.01',
                    'placeholder': 'Ej. 450000.00',
                }
            ),
            'imagen_url': forms.URLInput(
                attrs={
                    'class': 'campo-input',
                    'placeholder': 'https://ejemplo.com/anillo.jpg (opcional)',
                }
            ),
            'activo': forms.CheckboxInput(attrs={'class': 'campo-check'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Mostramos solo colecciones activas ordenadas alfabéticamente
        self.fields['coleccion'].queryset = Coleccion.objects.filter(
            activa=True
        ).order_by('nombre')
        self.fields['coleccion'].empty_label = 'Selecciona una colección'

    def clean_precio(self):
        precio = self.cleaned_data.get('precio')
        if precio is not None and precio <= 0:
            raise forms.ValidationError('El precio debe ser mayor que cero.')
        return precio
