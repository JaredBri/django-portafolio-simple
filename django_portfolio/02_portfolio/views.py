from datetime import timedelta

from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from .correo import enviar_aviso
from .forms import ContactoForm
from .models import Mensaje, Project

MAX_MENSAJES_POR_HORA = 20


# Create your views here.
def home(request, form=None):
    projects = Project.objects.all()
    return render(request, "home.html", {"projects": projects, "form": form or ContactoForm()})


@require_POST
def contacto(request):
    form = ContactoForm(request.POST)
    if not form.is_valid():
        return home(request, form)

    # Si el campo trampa viene lleno es un bot: se responde igual, pero se descarta
    if not form.cleaned_data['sitio_web']:
        hace_una_hora = timezone.now() - timedelta(hours=1)
        if Mensaje.objects.filter(creado__gte=hace_una_hora).count() >= MAX_MENSAJES_POR_HORA:
            form.add_error(None, 'Hay demasiados mensajes en este momento. Inténtalo más tarde.')
            return home(request, form)

        mensaje = form.save()  # primero se guarda: si el correo falla, no se pierde
        if enviar_aviso(mensaje):
            mensaje.correo_enviado = True
            mensaje.save(update_fields=['correo_enviado'])

    messages.success(request, '¡Gracias! Recibí tu mensaje y te responderé por correo.')
    return redirect(reverse('home') + '#Contacto')
