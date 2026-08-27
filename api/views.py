from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def cardapio(request):
    return render(request, 'cardapio.html')

def login(request):
    return render(request, 'login.html')

def carrinho(request):
    return render(request, 'carrinho.html')

def cadastro(request): 
    return render(request, 'cadastro.html')

def esqueceusenha(request):
    return render(request, 'esqueceu_senha.html')