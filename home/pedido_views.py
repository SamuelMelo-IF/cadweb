
from django.contrib import messages
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404

from .models import Pedido, ItemPedido, Cliente, Estoque
from .forms import PedidoForm, ItemPedidoForm


def pedido(request):
    lista = Pedido.objects.all().order_by('-id')

    contexto = {
        'lista': lista,
    }

    return render(request, 'pedidos/lista.html', contexto)


def novo_pedido(request, id):
    cliente = get_object_or_404(Cliente, pk=id)
    novo_pedido = Pedido(cliente=cliente)

    if request.method == 'POST':
        form = PedidoForm(request.POST, instance=novo_pedido)

        if form.is_valid():
            novo = form.save()
            messages.success(request, 'Pedido cadastrado com sucesso!')
            return redirect('detalhes_pedido', id=novo.pk)

    else:
        form = PedidoForm(instance=novo_pedido)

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
            item_pedido = form.save(commit=False)
            item_pedido.pedido = pedido

            try:
                with transaction.atomic():
                    estoque = Estoque.objects.select_for_update().get(
                        produto=item_pedido.produto
                    )

                    if item_pedido.qtde <= 0:
                        messages.error(
                            request,
                            'A quantidade deve ser maior que zero.'
                        )

                    elif estoque.qtde < item_pedido.qtde:
                        messages.error(
                            request,
                            f'Estoque insuficiente. '
                            f'Disponível: {estoque.qtde}.'
                        )

                    else:
                        item_pedido.preco = item_pedido.produto.preco
                        estoque.qtde -= item_pedido.qtde

                        estoque.save()
                        item_pedido.save()

                        messages.success(
                            request,
                            'Produto adicionado ao pedido com sucesso!'
                        )

                        return redirect('detalhes_pedido', id=pedido.pk)

            except Estoque.DoesNotExist:
                messages.error(
                    request,
                    'Não existe estoque cadastrado para este produto.'
                )

        else:
            messages.error(request, 'Erro ao adicionar produto.')

    else:
        item = ItemPedido(pedido=pedido)
        form = ItemPedidoForm(instance=item)

    contexto = {
        'pedido': pedido,
        'form': form,
    }

    return render(request, 'pedidos/detalhes.html', contexto)


def editar_item_pedido(request, id):
    item = get_object_or_404(ItemPedido, pk=id)
    pedido_id = item.pedido.pk

    if request.method == 'POST':
        form = ItemPedidoForm(request.POST, instance=item)

        if form.is_valid():
            nova_quantidade = form.cleaned_data['qtde']

            try:
                with transaction.atomic():
                    estoque = Estoque.objects.select_for_update().get(
                        produto=item.produto
                    )

                    quantidade_anterior = item.qtde

                    estoque_disponivel = (
                        estoque.qtde + quantidade_anterior
                    )

                    if nova_quantidade <= 0:
                        messages.error(
                            request,
                            'A quantidade deve ser maior que zero.'
                        )

                    elif nova_quantidade > estoque_disponivel:
                        messages.error(
                            request,
                            f'Estoque insuficiente. '
                            f'Disponível: {estoque_disponivel}.'
                        )

                    else:
                        estoque.qtde = (
                            estoque_disponivel - nova_quantidade
                        )

                        item.qtde = nova_quantidade

                        estoque.save()
                        item.save()

                        messages.success(
                            request,
                            'Item atualizado com sucesso!'
                        )

                        return redirect(
                            'detalhes_pedido',
                            id=pedido_id
                        )

            except Estoque.DoesNotExist:
                messages.error(
                    request,
                    'Não existe estoque cadastrado para este produto.'
                )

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

    if request.method != 'POST':
        messages.error(request, 'Operação inválida.')
        return redirect('detalhes_pedido', id=pedido_id)

    try:
        with transaction.atomic():
            estoque = Estoque.objects.select_for_update().get(
                produto=item.produto
            )

            estoque.qtde += item.qtde
            estoque.save()

            item.delete()

        messages.success(
            request,
            'Produto removido e quantidade devolvida ao estoque!'
        )

    except Estoque.DoesNotExist:
        messages.error(
            request,
            'Não existe estoque cadastrado para este produto. '
            'O item não foi removido.'
        )

    return redirect('detalhes_pedido', id=pedido_id)


def remover_pedido(request, id):
    pedido = get_object_or_404(Pedido, pk=id)

    if request.method != 'POST':
        messages.error(request, 'Operação inválida.')
        return redirect('pedido')

    try:
        with transaction.atomic():
            itens = list(
                pedido.itempedido_set.select_related('produto')
            )

            estoques = []

            for item in itens:
                estoque = Estoque.objects.select_for_update().get(
                    produto=item.produto
                )
                estoques.append((estoque, item.qtde))

            for estoque, quantidade in estoques:
                estoque.qtde += quantidade
                estoque.save()

            pedido.delete()

        messages.success(
            request,
            'Pedido removido e produtos devolvidos ao estoque!'
        )

    except Estoque.DoesNotExist:
        messages.error(
            request,
            'Não foi possível remover o pedido: '
            'um dos produtos não possui estoque cadastrado.'
        )

    return redirect('pedido')
