from django.urls import path
from config import settings
from django.conf.urls.static import static
from . import views


urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('produtos/', views.produtos, name='produtos'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('login/', views.login_usuario, name='login'),
    path('logout/', views.logout_usuario, name='logout'),
    path('cadastrar_produto/', views.cadastrar_produto, name='cadastrar_produto'),
    path('pesquisa/', views.pesquisa, name='pesquisa'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)