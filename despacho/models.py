from django.db import models
from django.contrib.auth.models import User

class Produto(models.Model):
    vendedor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
)

    imagem = models.ImageField(upload_to='produtos/')
    nome = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.TextField(
    max_length=100,
    default="Sem categoria"
)
    descricao = models.TextField()
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


