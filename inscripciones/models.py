from django.db import models

class Inscrito(models.Model):
    TALLAS = [
        ("S", "Small"),
        ("M", "Medium"),
        ("L", "Large"),
        ("XL","Extra Large"),
    ]

    nombre = models.CharField(max_length=150)
    email = models.EmailField()
    telefono = models.CharField(max_length=20)
    matricula = models.CharField(max_length=20, blank=True, null=True)
    talla = models.CharField(max_length=3, choices=TALLAS)
    numero_corredor = models.PositiveIntegerField(unique=True, blank=True, null=True)
    comprobante_pago = models.FileField(upload_to="comprobantes/", blank=True, null=True)
    pago_confirmado = models.BooleanField(default=False)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Asigna número de corredor automáticamente si no tiene
        if not self.numero_corredor:
            last = Inscrito.objects.order_by('-numero_corredor').first()
            self.numero_corredor = 1 if not last else last.numero_corredor + 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nombre} - {self.talla} - #{self.numero_corredor}"
