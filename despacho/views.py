from django.shortcuts import render
from despacho.models import Produto
from .forms import CadastroForm

def inicio(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/inicio.html', {'produtos': produtos})

def produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/produtos.html', {'produtos': produtos})



def cadastro(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = CadastroForm()
    return render(request, 'loja/cadastro.html', {'form': form})