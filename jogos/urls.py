from django.urls import path
from .views import lista_jogos

urlpatterns = [
    path('jhonata-library/', lista_jogos, name='lista_jogos'),
]