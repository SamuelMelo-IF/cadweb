
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.apps import apps
from django.db.models import Q, CharField, TextField

from .models import Categoria, Cliente, Produto, Estoque
from .forms import CategoriaForm, ClienteForm, ProdutoForm, EstoqueForm


def index(request):
    return render(request, 'index.html')


################################ CATEGORIA ################################

def categoria(request):
    contexto = {
        'lista': Categoria.objects.all().order_by('-id'),
    }
    return render(request, 'categoria/lista.html', contexto)


def form_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('categoria')
    else:
        form = CategoriaForm()

    contexto = {'form': form}
    return render(request, 'categoria/formulario.html', contexto)


def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, pk=id)

    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)

        if form.is_valid():
            form.save()
            return redirect('categoria')
    else:
        form = CategoriaForm(instance=categoria)

    return render(request, 'categoria/formulario.html', {'form': form})


@require_POST
def remover_categoria(request, id):
    categoria = get_object_or_404(Categoria, pk=id)
    categoria.delete()
    return redirect('categoria')


def detalhes_categoria(request, id):
    categoria = get_object_or_404(Categoria, pk=id)

    contexto = {'categoria': categoria}
    return render(request, 'categoria/detalhes.html', contexto)


################################ CLIENTE ################################

def cliente(request):
    contexto = {
        'lista': Cliente.objects.all().order_by('-id'),
    }
    return render(request, 'cliente/lista.html', contexto)


def form_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('cliente')
    else:
        form = ClienteForm()

    contexto = {'form': form}
    return render(request, 'cliente/formulario.html', contexto)


def editar_cliente(request, id):
    cliente = get_object_or_404(Cliente, pk=id)

    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)

        if form.is_valid():
            form.save()
            return redirect('cliente')
    else:
        form = ClienteForm(instance=cliente)

    return render(request, 'cliente/formulario.html', {'form': form})


@require_POST
def remover_cliente(request, id):
    cliente = get_object_or_404(Cliente, pk=id)
    cliente.delete()
    return redirect('cliente')


################################ PRODUTO ################################

def produto(request):
    lista = Produto.objects.all().order_by('-id')

    # Garante que todos os produtos tenham um registro de estoque.
    for item in lista:
        Estoque.objects.get_or_create(
            produto=item,
            defaults={'qtde': 0}
        )

    contexto = {
        'lista': lista,
    }

    return render(request, 'produto/lista.html', contexto)


def form_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)

        if form.is_valid():
            produto = form.save()

            # Cria o estoque inicial do produto.
            Estoque.objects.get_or_create(
                produto=produto,
                defaults={'qtde': 0}
            )

            return redirect('produto')
    else:
        form = ProdutoForm()

    return render(request, 'produto/formulario.html', {'form': form})


def editar_produto(request, id):
    produto = get_object_or_404(Produto, pk=id)

    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)

        if form.is_valid():
            form.save()
            return redirect('produto')
    else:
        form = ProdutoForm(instance=produto)

    return render(request, 'produto/formulario.html', {
        'form': form,
        'produto': produto,
    })


@require_POST
def remover_produto(request, id):
    produto = get_object_or_404(Produto, pk=id)
    produto.delete()
    return redirect('produto')


def detalhes_produto(request, id):
    produto = get_object_or_404(Produto, pk=id)

    # Garante que o produto tenha um registro de estoque.
    Estoque.objects.get_or_create(
        produto=produto,
        defaults={'qtde': 0}
    )

    contexto = {'produto': produto}
    return render(request, 'produto/detalhes.html', contexto)


################################ ESTOQUE ################################

def ajustar_estoque(request, id):
    produto = get_object_or_404(Produto, pk=id)

    estoque, criado = Estoque.objects.get_or_create(
        produto=produto,
        defaults={'qtde': 0}
    )

    if request.method == 'POST':
        form = EstoqueForm(request.POST, instance=estoque)

        if form.is_valid():
            form.save()
            return redirect('produto')
    else:
        form = EstoqueForm(instance=estoque)

    return render(request, 'produto/estoque.html', {
        'form': form,
        'produto': produto,
    })


################################ AUTOCOMPLETE ################################

def buscar_dados(request, modelo):
    """
    View genérica para pesquisar registros de qualquer modelo
    e retornar os resultados no formato JSON.
    """

    termo = request.GET.get('q', '').strip()

    # Identifica a aplicação e o modelo solicitados.
    try:
        app_label, model_name = modelo.split('.')
        model = apps.get_model(app_label, model_name)
    except (ValueError, LookupError):
        return JsonResponse([], safe=False)

    # Sem termo de pesquisa, retorna uma lista vazia.
    if not termo:
        return JsonResponse([], safe=False)

    # Identifica os campos de texto disponíveis no modelo.
    campos_texto = [
        campo.name
        for campo in model._meta.get_fields()
        if isinstance(campo, (CharField, TextField))
        and campo.concrete
    ]

    # Monta uma pesquisa que considera todos os campos de texto.
    consulta = Q()

    for campo in campos_texto:
        consulta |= Q(**{f'{campo}__icontains': termo})

    # Realiza a consulta no banco de dados.
    registros = model.objects.filter(consulta).distinct()[:10]

    # Organiza os resultados para o jQuery UI Autocomplete.
    resultados = [
        {
            'label': str(registro),
            'value': registro.pk
        }
        for registro in registros
    ]

    return JsonResponse(resultados, safe=False)
