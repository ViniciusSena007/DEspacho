from urllib import request
from django.shortcuts import render
from despacho.models import Produto
from .forms import CadastroForm
from django.views.decorators.csrf import requires_csrf_token

def inicio(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/inicio.html', {'produtos': produtos})

def produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/produtos.html', {'produtos': produtos})

def pesquisa(request):
    produtos = Produto.objects.all()
    if request.method == "POST":
        pesquisaInput = request.POST['pesquisaInput']
        resultado = Produto.objects.filter(categoria__contains=pesquisaInput)
        return render(request, 'loja/pesquisa.html', {'produtos': produtos,'pesquisaInput': pesquisaInput, 'resultado' : resultado })
    else:
        return render(request, 'loja/pesquisa.html', {'produtos': produtos})




def cadastro(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = CadastroForm()
    return render(request, 'loja/cadastro.html', {'form': form})



