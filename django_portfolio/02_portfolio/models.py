from django.db import models

#siempre importar apps para get_model
# from django.apps import apps

# Create your models here.
class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='portfolio/images/')
    category = models.CharField(max_length=20)
    url = models.URLField(blank=True)
    created =  models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    video = models.FileField(upload_to='portfolio/videos', blank=True, null=True)

    # Si se quisiera relacionarlo con Post sin importar nada:
    # blog_post = models.ForeignKey(
    #     'blog.Post', on_delete=models.CASCADE, null=True, blank=True
    # )


    # def mi_metodo_ejemplo(self):
    # Aquí dentro de un método es SEGURO llamar a get_model, siempre hacerlo dentro de una función en views o models.
    #     Post = apps.get_model('blog', 'Post')
    #     return Post.objects.all()

    def __str__(self):
        return self.title

    def tipologia(self):
        return f"Proyecto web - { self.category }"

    


# Mensajes que llegan desde el formulario de contacto
class Mensaje(models.Model):
    ASUNTOS = [
        ('consulta', 'Consulta general'),
        ('colaboracion', 'Colaboración'),
        ('error', 'Reportar error'),
    ]

    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    asunto = models.CharField(max_length=20, choices=ASUNTOS)
    mensaje = models.TextField(max_length=3000)
    creado = models.DateTimeField(auto_now_add=True)
    correo_enviado = models.BooleanField(default=False)

    class Meta:
        ordering = ['-creado']

    def __str__(self):
        return f"{self.nombre} - {self.get_asunto_display()}"
