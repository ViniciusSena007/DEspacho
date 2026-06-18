from django.contrib import admin
from .models import Cadastro, Produto

admin.site.register(Produto)
# Register your models here.
@admin.register(Cadastro)
class CadastroAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'telefone')