from django.shortcuts import render

# Create your views here.
def home(request):

    #variáveis que vou enviar para o template
    context = {
        'name': 'Arthur',
        'sobrenome': 'Meneses'
    }
  
    # o segundo parâmetro é o nome do template que quero renderizar
    return render(request, 'home.html', context)

def contato(request):
    return render(request, 'contato.html')

def exibir_produtos(request):
    produtos = [
        {'nome': 'Produto 1', 'preco': 10.99},
        {'nome': 'Produto 2', 'preco': 20.99},
        {'nome': 'Produto 3', 'preco': 30.99},
    ]
    context = {
        'produtos': produtos
    }
    return render(request, 'produtos.html', context)
