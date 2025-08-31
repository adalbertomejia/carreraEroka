from django.contrib import admin
from django.urls import path
from inscripciones import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.registro, name='registro'),
    path('subir-comprobante/', views.subir_comprobante, name='subir_comprobante'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)