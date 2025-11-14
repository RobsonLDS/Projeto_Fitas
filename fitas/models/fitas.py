from django.db import models

# Create your models here.
class Fitas(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    titulo = models.TextField(null=True, blank=True)
    descricao = models.TextField(null=True, blank=True)

    def get_created_at(self):
        return self.created_at

    def get_updated_at(self):
        return self.updated_at

    def get_titulo(self):
        return self.titulo

    def get_descricao(self):
        return self.descricao