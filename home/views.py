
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

    return render(request, 'categoria/formulario.html', {'form': form})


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
    return render(request, 'categoria/detalhes.html', {'categoria': categoria})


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

    return render(request, 'cliente/formulario.html', {'form': form})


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

    for item in lista:
        Estoque.objects.get_or_create(
            produto=item,
            defaults={'qtde': 0}
        )

    return render(request, 'produto/lista.html', {'lista': lista})


def form_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)

        if form.is_valid():
            produto = form.save()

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

    Estoque.objects.get_or_create(
        produto=produto,
        defaults={'qtde': 0}
    )

    return render(request, 'produto/detalhes.html', {'produto': produto})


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
    Pesquisa registros de um modelo e retorna os resultados em JSON
    para utilização pelo jQuery UI Autocomplete.
    """

    termo = request.GET.get('q', '').strip()

    if not termo:
        return JsonResponse([], safe=False)

    try:
        app_label, model_name = modelo.split('.')
        model = apps.get_model(app_label, model_name)
    except (ValueError, LookupError):
        return JsonResponse([], safe=False)

    if model is None or app_label != 'home':
        return JsonResponse([], safe=False)

    campos_texto = [
        campo.name
        for campo in model._meta.get_fields()
        if isinstance(campo, (CharField, TextField))
        and campo.concrete
    ]

    if not campos_texto:
        return JsonResponse([], safe=False)

    consulta = Q()

    for campo in campos_texto:
        consulta |= Q(**{f'{campo}__icontains': termo})

    registros = model.objects.filter(consulta).distinct()[:10]

    resultados = [
        {
            'label': str(registro),
            'value': registro.pk,
        }
        for registro in registros
    ]

    return JsonResponse(resultados, safe=False)


################################ TESTES ################################

def teste1(request):
    return render(request, 'testes/teste1.html')


def teste2(request):
    return render(request, 'testes/teste2.html')
