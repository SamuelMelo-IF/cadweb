
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from .models import Pedido, ItemPedido, Cliente
from .forms import PedidoForm, ItemPedidoForm


def pedido(request):
    lista = Pedido.objects.all().order_by('-id')

    contexto = {
        'lista': lista,
    }

    return render(request, 'pedidos/lista.html', contexto)


def novo_pedido(request, id):
    cliente = get_object_or_404(Cliente, pk=id)

    pedido = Pedido(cliente=cliente)

    if request.method == 'POST':
        form = PedidoForm(request.POST, instance=pedido)

        if form.is_valid():
            novo = form.save()
            messages.success(request, 'Pedido cadastrado com sucesso!')
            return redirect('detalhes_pedido', id=novo.pk)

    else:
        form = PedidoForm(instance=pedido)

    contexto = {
        'form': form,
        'cliente': cliente,
    }

    return render(request, 'pedidos/formulario.html', contexto)


def detalhes_pedido(request, id):
    pedido = get_object_or_404(Pedido, pk=id)

    if request.method == 'POST':
        form = ItemPedidoForm(request.POST)

        if form.is_valid():
            item = form.save(commit=False)
            item.pedido = pedido
            item.preco = item.produto.preco
            item.save()

            messages.success(request, 'Produto adicionado ao pedido!')
            return redirect('detalhes_pedido', id=pedido.pk)

        messages.error(request, 'Verifique os dados do produto.')

    else:
        item_pedido = ItemPedido(pedido=pedido)
        form = ItemPedidoForm(instance=item_pedido)

    contexto = {
        'pedido': pedido,
        'form': form,
    }

    return render(request, 'pedidos/detalhes.html', contexto)


def editar_item_pedido(request, id):
    item = get_object_or_404(ItemPedido, pk=id)

    if request.method == 'POST':
        form = ItemPedidoForm(request.POST, instance=item)

        if form.is_valid():
            item_editado = form.save(commit=False)
            item_editado.preco = item.produto.preco
            item_editado.save()

            messages.success(request, 'Item atualizado com sucesso!')

            return redirect('detalhes_pedido', id=item.pedido.pk)

    else:
        form = ItemPedidoForm(instance=item)

    contexto = {
        'form': form,
        'item': item,
        'pedido': item.pedido,
    }

    return render(request, 'pedidos/editar_item.html', contexto)


def remover_item_pedido(request, id):
    item = get_object_or_404(ItemPedido, pk=id)
    pedido_id = item.pedido.pk

    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Produto removido do pedido!')
    else:
        messages.error(request, 'Operação inválida.')

    return redirect('detalhes_pedido', id=pedido_id)


def remover_pedido(request, id):
    pedido = get_object_or_404(Pedido, pk=id)

    if request.method == 'POST':
        pedido.delete()
        messages.success(request, 'Pedido removido com sucesso!')
    else:
        messages.error(request, 'Operação inválida.')

    return redirect('pedido')
