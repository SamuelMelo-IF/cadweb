from django.contrib import messages
from django.shortcuts import render, redirect

from .models import Pedido, ItemPedido
from .forms import PedidoForm, ItemPedidoForm


def pedido(request):
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        if form.is_valid():
            novo = form.save()
            return redirect('detalhes_pedido', id=novo.pk)
    else:
        form = PedidoForm()

    contexto = {
        'lista': Pedido.objects.all().order_by('-id'),
        'form': form,
    }
    return render(request, 'pedido/lista.html', contexto)


def detalhes_pedido(request, id):
    try:
        pedido = Pedido.objects.get(pk=id)
    except Pedido.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('pedido')

    if request.method == 'GET':
        item_pedido = ItemPedido(pedido=pedido)
        form = ItemPedidoForm(instance=item_pedido)
    else:
        form = ItemPedidoForm(request.POST)
        # aguardando implementação do POST: salvar item

    contexto = {
        'pedido': pedido,
        'form': form,
    }
    return render(request, 'pedido/detalhes.html', contexto)