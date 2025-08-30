import csv
from django.http import HttpResponse
from django.utils.html import format_html

from django.contrib import admin
from unfold.admin import ModelAdmin  # <- Hereda de Unfold
from .models import Inscrito

# Función para exportar a CSV
def export_inscritos_csv(modeladmin, request, queryset):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="inscritos.csv"'

    writer = csv.writer(response)
    # Cabecera
    writer.writerow(['Nombre', 'Email', 'Teléfono', 'Matrícula', 'Talla', 'Fecha registro'])
    
    for inscrito in queryset:
        writer.writerow([
            inscrito.nombre,
            inscrito.email,
            inscrito.telefono,
            inscrito.matricula,
            inscrito.talla,
            inscrito.fecha_registro,
        ])
    
    return response

export_inscritos_csv.short_description = "Exportar seleccionados a CSV"

# --------------------------------------
# Admin de Inscrito con columna de comprobante
# --------------------------------------
@admin.register(Inscrito)
class InscritoAdmin(ModelAdmin):  # <- Hereda de Unfold
    list_display = ('nombre', 'talla', 'numero_corredor', 'pago_confirmado', 'ver_comprobante')
    list_filter = ('talla', 'pago_confirmado')
    search_fields = ('nombre', 'email', 'matricula')
    actions = [export_inscritos_csv]

    def ver_comprobante(self, obj):
        """Muestra un enlace al archivo comprobante_pago si existe"""
        if obj.comprobante_pago:
            return format_html('<a href="{}" target="_blank">Ver comprobante</a>', obj.comprobante_pago.url)
        return "-"
    
    ver_comprobante.short_description = "Comprobante"
