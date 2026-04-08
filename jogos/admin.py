from django.contrib import admin
from .models import Jogo

@admin.register(Jogo)
class JogoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'genero', 'plataforma', 'preco', 'destaque', 'nome_imagem')
    search_fields = ('titulo', 'genero', 'plataforma')
    list_filter = ('plataforma', 'destaque')