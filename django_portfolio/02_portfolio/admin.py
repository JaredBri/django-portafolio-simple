from django.contrib import admin
from .models import Mensaje, Project
# Register your models here.

admin.site.register(Project)


@admin.register(Mensaje)
class MensajeAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'email', 'asunto', 'creado', 'correo_enviado']
    readonly_fields = ['nombre', 'email', 'asunto', 'mensaje', 'creado', 'correo_enviado']

    def has_add_permission(self, request):
        return False
