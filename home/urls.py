
from django.urls import path
from . import views, pedido_views

urlpatterns = [
    path('', views.index, name="index"),

    # CATEGORIA
    path('categoria/', views.categoria, name='categoria'),
    path('categoria/formulario/', views.form_categoria, name='form_categoria'),
    path('categoria/editar/<int:id>/', views.editar_categoria, name='editar_categoria'),
    path('categoria/remover/<int:id>/', views.remover_categoria, name='remover_categoria'),
    path('categoria/detalhes/<int:id>/', views.detalhes_categoria, name='detalhes_categoria'),

    # CLIENTE
    path('cliente/', views.cliente, name='cliente'),
    path('cliente/form/', views.form_cliente, name='form_cliente'),
    path('cliente/editar/<int:id>/', views.editar_cliente, name='editar_cliente'),
    path('cliente/remover/<int:id>/', views.remover_cliente, name='remover_cliente'),

    # PRODUTO
    path('produto/', views.produto, name='produto'),
    path('produto/form/', views.form_produto, name='form_produto'),
    path('produto/editar/<int:id>/', views.editar_produto, name='editar_produto'),
    path('produto/detalhes/<int:id>/', views.detalhes_produto, name='detalhes_produto'),
    path('produto/remover/<int:id>/', views.remover_produto, name='remover_produto'),

    # ESTOQUE
    path('produto/estoque/<int:id>/', views.ajustar_estoque, name='ajustar_estoque'),

    # PEDIDO
    path('pedido/', pedido_views.pedido, name='pedido'),
    path('pedido/form/<int:id>/', pedido_views.novo_pedido, name='novo_pedido'),
    path('pedido/detalhes/<int:id>/', pedido_views.detalhes_pedido, name='detalhes_pedido'),
    path('pedido/remover/<int:id>/', pedido_views.remover_pedido, name='remover_pedido'),

    # ITENS DO PEDIDO
    path('pedido/item/editar/<int:id>/', pedido_views.editar_item_pedido, name='editar_item_pedido'),
    path('pedido/item/remover/<int:id>/', pedido_views.remover_item_pedido, name='remover_item_pedido'),

    # BUSCA AJAX
    path('buscar_dados/<str:modelo>/', views.buscar_dados, name='buscar_dados'),

    # TESTES DE AUTOCOMPLETE
    path('teste1/', views.teste1, name='teste1'),
    path('teste2/', views.teste2, name='teste2'),
]
