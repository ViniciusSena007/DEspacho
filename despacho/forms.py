from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Produto

class CadastroUsuarioForm(UserCreationForm):
    pass

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['imagem', 'nome', 'preco', 'descricao']