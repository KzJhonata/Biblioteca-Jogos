from django.db import models

class Jogo(models.Model):
    titulo = models.CharField(max_length=120)
    genero = models.CharField(max_length=80)
    plataforma = models.CharField(max_length=80, default='PC')
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    descricao = models.TextField()
    nome_imagem = models.CharField(max_length=120, help_text='Ex: death-stranding.jpg')
    destaque = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo