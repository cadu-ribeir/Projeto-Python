from django.urls import path
from .views import home, cardapio, login, carrinho, cadastro, esqueceusenha

urlpatterns = [
    path('', home, name='home'),
    path('cardapio/', cardapio, name='cardapio'),
    path('login/', login, name='login'),
    path('carrinho/', carrinho, name='carrinho'),
    path('cadastro/', cadastro, name='cadastro'),
    path('esqueceu_senha/', esqueceusenha, name='esqueceusenha'),
]