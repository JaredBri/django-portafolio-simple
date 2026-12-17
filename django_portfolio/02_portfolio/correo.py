import json
import logging
import urllib.request

from django.conf import settings

logger = logging.getLogger(__name__)


def enviar_aviso(mensaje):
    """Envia el mensaje a tu correo con la API de Resend. Devuelve True si se envio."""
    if not settings.RESEND_API_KEY or not settings.CONTACTO_EMAIL:
        logger.warning('Faltan RESEND_API_KEY o CONTACTO_EMAIL: solo se guardo en el admin')
        return False

    datos = {
        'from': 'Portafolio <onboarding@resend.dev>',
        'to': [settings.CONTACTO_EMAIL],
        'reply_to': mensaje.email,
        'subject': f'[Portafolio] {mensaje.get_asunto_display()}',
        'text': f'De: {mensaje.nombre} <{mensaje.email}>\n\n{mensaje.mensaje}',
    }
    peticion = urllib.request.Request(
        settings.RESEND_URL,
        data=json.dumps(datos).encode(),
        headers={
            'Authorization': f'Bearer {settings.RESEND_API_KEY}',
            'Content-Type': 'application/json',
            'User-Agent': 'portafolio-django/1.0',
        },
    )
    try:
        with urllib.request.urlopen(peticion, timeout=10):
            return True
    except OSError as error:  # incluye errores HTTP, de red y de tiempo de espera
        logger.error('No se pudo enviar el correo: %s', error)
        return False
