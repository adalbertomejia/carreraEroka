from django.contrib import admin
from django.urls import path
from inscripciones import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.registro, name='registro'),
    path('subir-comprobante/', views.subir_comprobante, name='subir_comprobante'),
]
