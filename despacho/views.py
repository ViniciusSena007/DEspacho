from django.shortcuts import render, redirect
from despacho.models import Produto
from .forms import CadastroUsuarioForm, ProdutoForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def inicio(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/inicio.html', {'produtos': produtos})

def produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/produtos.html', {'produtos': produtos})

def login_usuario(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('inicio')

    return render(request, 'loja/login.html')

@login_required
def logout_usuario(request):
    logout(request)
    return redirect('inicio')

def cadastro(request):

    if request.method == 'POST':
        form = CadastroUsuarioForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = CadastroUsuarioForm()

    return render(
        request,
        'loja/cadastro.html',
        {'form': form}
    )

@login_required
def cadastrar_produto(request):

    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES)

        if form.is_valid():
            produto = form.save(commit=False)
            produto.vendedor = request.user
            produto.save()

            return redirect('produtos')

    else:
        form = ProdutoForm()

    return render(
        request,
        'loja/cadastrar_produto.html',
        {'form': form}
    )

def pesquisa(request):
    produtos = Produto.objects.all()
    if request.method == "POST":
        pesquisaInput = request.POST['pesquisaInput']
        resultado = Produto.objects.filter(categoria__contains=pesquisaInput)
        return render(request, 'loja/pesquisa.html', {'produtos': produtos,'pesquisaInput': pesquisaInput, 'resultado' : resultado })
    else:
        return render(request, 'loja/pesquisa.html', {'produtos': produtos})
