from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import *
from .forms import *

################################ PRODUTO ################################

def produto(request):
    contexto = {
        'lista': Produto.objects.all().order_by('-id'),
    }
    return render(request, 'produto/lista.html', contexto)


def form_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('produto')

    else:
        form = ProdutoForm()

    return render(request, 'produto/formulario.html', {
        'form': form,
    })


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

    contexto = {
        'produto': produto,
    }

    return render(request, 'produto/detalhes.html', contexto)
