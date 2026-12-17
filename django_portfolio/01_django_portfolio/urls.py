from django.contrib import admin
from django.urls import path, include, re_path
from django.views.static import serve
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('02_portfolio.urls')),
    path('blog/', include('03_blog.urls')),
    # static() solo funciona con DEBUG=True; esta ruta muestra las imagenes tambien en produccion
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]
