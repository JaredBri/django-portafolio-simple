"""Guarda las imagenes y videos que subes desde el admin en Cloudinary.

Render (plan gratuito) borra su disco cada vez que el sitio se reinicia, por eso
los archivos no pueden quedar ahi. Cloudinary los guarda de forma permanente y
los entrega desde servidores rapidos (CDN), ya optimizados para cada navegador.
"""
import secrets
from pathlib import PurePosixPath

import cloudinary.uploader
from cloudinary.utils import cloudinary_url
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible

EXTENSIONES_VIDEO = {'.mp4', '.mov', '.webm', '.m4v'}


@deconstructible
class CloudinaryStorage(Storage):

    def _tipo(self, name):
        return 'video' if PurePosixPath(name).suffix.lower() in EXTENSIONES_VIDEO else 'image'

    def _public_id(self, name):
        return str(PurePosixPath(name).with_suffix(''))

    def get_available_name(self, name, max_length=None):
        # Un sufijo al azar evita que un archivo nuevo reemplace a otro con el mismo nombre
        ruta = PurePosixPath(name)
        return str(ruta.with_name(f'{ruta.stem}_{secrets.token_hex(4)}{ruta.suffix}'))

    def _save(self, name, content):
        content.seek(0)
        opciones = {
            'public_id': self._public_id(name),
            'resource_type': self._tipo(name),
            'overwrite': False,
        }
        if opciones['resource_type'] == 'video':
            cloudinary.uploader.upload_large(content, **opciones)
        else:
            cloudinary.uploader.upload(content, **opciones)
        return name

    def exists(self, name):
        return False

    def delete(self, name):
        cloudinary.uploader.destroy(self._public_id(name), resource_type=self._tipo(name))

    def url(self, name):
        if self._tipo(name) == 'video':
            url, _ = cloudinary_url(
                self._public_id(name), resource_type='video', format='mp4',
                secure=True, quality='auto', width=1280, crop='limit',
            )
        else:
            url, _ = cloudinary_url(
                self._public_id(name), resource_type='image', secure=True,
                fetch_format='auto', quality='auto', width=1200, crop='limit',
            )
        return url
