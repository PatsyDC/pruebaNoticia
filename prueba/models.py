from django.db import models

class Noticia(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    fecha = models.DateTimeField()
    image = models.ImageField(upload_to='prueba/images')

    def __str__(self):
        return self.titulo
    
    
