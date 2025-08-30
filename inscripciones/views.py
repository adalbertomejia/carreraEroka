from django.shortcuts import render, redirect
from .forms import InscripcionForm, ComprobanteForm
from .models import Inscrito
from django.contrib import messages

from django.db import models

def registro(request):
    if request.method == 'POST':
        form = InscripcionForm(request.POST)
        if form.is_valid():
            inscrito = form.save(commit=False)
            # Asignar numero_corredor automático
            max_num = Inscrito.objects.aggregate(models.Max('numero_corredor'))['numero_corredor__max'] or 0
            inscrito.numero_corredor = max_num + 1
            inscrito.save()
            return render(request, 'inscripciones/confirmacion.html', {'inscrito': inscrito})
    else:
        form = InscripcionForm()
    return render(request, 'inscripciones/registro.html', {'form': form})

def subir_comprobante(request):
    if request.method == 'POST':
        form = ComprobanteForm(request.POST, request.FILES)
        if form.is_valid():
            numero = form.cleaned_data['numero_corredor']
            comprobante = form.cleaned_data['comprobante_pago']
            try:
                inscrito = Inscrito.objects.get(numero_corredor=numero)
                inscrito.comprobante_pago = comprobante
                inscrito.save()
                messages.success(request, "Comprobante subido correctamente.")
                return redirect('registro')
            except Inscrito.DoesNotExist:
                messages.error(request, "Número de corredor no válido.")
    else:
        form = ComprobanteForm()
    return render(request, 'inscripciones/subir_comprobante.html', {'form': form})
