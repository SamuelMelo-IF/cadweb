from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import *
from .forms import *


def index(request):
    return render(request, 'index.html')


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

    contexto = {
        'form': form,
    }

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

    contexto = {
        'categoria': categoria,
    }

    return render(request, 'categoria/detalhes.html', contexto)