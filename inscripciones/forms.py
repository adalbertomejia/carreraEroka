from django import forms
from .models import Inscrito

class InscripcionForm(forms.ModelForm):
    class Meta:
        model = Inscrito
        fields = ['nombre', 'telefono', 'talla', 'email']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tu nombre'}),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 5544332211',
                'pattern': '^[0-9]{10}$',
                'title': 'Ingresa exactamente 10 dígitos numéricos',
                'required': True,
                'maxlength': '10',}),
            'talla': forms.Select(attrs={'class': 'form-select'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.com'}),
        }



from django import forms
from .models import Inscrito
from django.core.exceptions import ValidationError
import os

class ComprobanteForm(forms.Form):
    numero_corredor = forms.IntegerField(
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Tu número de corredor'})
    )
    comprobante_pago = forms.FileField(
        widget=forms.ClearableFileInput(attrs={'class': 'form-control'})
    )

    def clean_comprobante_pago(self):
        archivo = self.cleaned_data.get('comprobante_pago')
        if archivo:
            # Validar extensiones
            valid_extensions = ['.pdf', '.png', '.jpg', '.jpeg']
            ext = os.path.splitext(archivo.name)[1].lower()
            if ext not in valid_extensions:
                raise ValidationError("Solo se permiten archivos PDF o imágenes (PNG/JPG).")
            
            # Validar tamaño máximo (5 MB)
            max_size = 5 * 1024 * 1024  # 5 MB
            if archivo.size > max_size:
                raise ValidationError("El archivo no puede superar 5 MB.")
        return archivo
