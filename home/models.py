
from decimal import Decimal

from django.db import models
from django.utils import timezone


class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    ordem = models.IntegerField()

    def __str__(self):
        return self.nome


class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=15, verbose_name="C.P.F")
    datanasc = models.DateField(verbose_name="Data de Nascimento")

    def __str__(self):
        return self.nome

    @property
    def datanascimento(self):
        if self.datanasc:
            return self.datanasc.strftime('%d/%m/%Y')
        return None


class Produto(models.Model):
    nome = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=10, decimal_places=2, blank=False)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    img_base64 = models.TextField(blank=True)

    def __str__(self):
        return self.nome

    @property
    def imagem_url(self):
        if not self.img_base64:
            return ''

        imagem = self.img_base64.strip()

        # Se já possui o prefixo, utiliza diretamente.
        if imagem.startswith('data:image/'):
            return imagem

        # Identifica o formato pelo conteúdo Base64.
        import base64

        try:
            dados = base64.b64decode(imagem)

            if dados.startswith(b'\xff\xd8\xff'):
                formato = 'jpeg'
            elif dados.startswith(b'\x89PNG\r\n\x1a\n'):
                formato = 'png'
            elif dados.startswith((b'GIF87a', b'GIF89a')):
                formato = 'gif'
            elif dados.startswith(b'RIFF') and dados[8:12] == b'WEBP':
                formato = 'webp'
            else:
                formato = 'jpeg'

            return f'data:image/{formato};base64,{imagem}'

        except Exception:
            return ''


class Estoque(models.Model):
    produto = models.OneToOneField(Produto, on_delete=models.CASCADE)
    qtde = models.IntegerField(default=0)

    def __str__(self):
        return f'{self.produto.nome} - {self.qtde}'


class Pedido(models.Model):
    NOVO = 1
    EM_ANDAMENTO = 2
    CONCLUIDO = 3
    CANCELADO = 4

    STATUS_CHOICES = [
        (NOVO, 'Novo'),
        (EM_ANDAMENTO, 'Em Andamento'),
        (CONCLUIDO, 'Concluído'),
        (CANCELADO, 'Cancelado'),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    produtos = models.ManyToManyField(Produto, through='ItemPedido')
    data_pedido = models.DateTimeField(default=timezone.now)
    status = models.IntegerField(
        choices=STATUS_CHOICES,
        default=NOVO
    )

    def __str__(self):
        return (
            f"Pedido {self.id} - Cliente: {self.cliente.nome} "
            f"- Status: {self.get_status_display()}"
        )

    @property
    def data_pedidof(self):
        if self.data_pedido:
            data = self.data_pedido

            if timezone.is_aware(data):
                data = timezone.localtime(data)

            return data.strftime('%d/%m/%Y %H:%M')

        return None

    @property
    def total(self):
        return sum(
            (item.total for item in self.itempedido_set.all()),
            Decimal('0.00')
        )

    @property
    def qtdeItens(self):
        return self.itempedido_set.count()


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    qtde = models.PositiveIntegerField(default=1)
    preco = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f'{self.produto.nome} ({self.qtde})'

    @property
    def total(self):
        return self.qtde * self.preco
