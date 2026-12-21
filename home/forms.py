
from datetime import date
from django import forms
from .models import Categoria, Cliente, Produto, Estoque, Pedido, ItemPedido


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome', 'ordem']


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nome', 'cpf', 'datanasc']
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome'
            }),
            'cpf': forms.TextInput(attrs={
                'class': 'cpf form-control',
                'placeholder': 'C.P.F'
            }),
            'datanasc': forms.DateInput(
                attrs={
                    'class': 'data form-control',
                    'placeholder': 'Data de Nascimento'
                },
                format='%d/%m/%Y',
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['datanasc'].input_formats = ['%d/%m/%Y']

    def clean_datanasc(self):
        datanasc = self.cleaned_data['datanasc']

        if datanasc > date.today():
            raise forms.ValidationError(
                "A data de nascimento não pode ser maior que a data atual."
            )

        return datanasc


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome', 'preco', 'categoria', 'img_base64']
        widgets = {
            'categoria': forms.HiddenInput(),
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome'
            }),
            'img_base64': forms.HiddenInput(
                attrs={
                    'class': 'img_init',
                    'data-canvas': '#imageCanvas'
                }
            ),
            'preco': forms.TextInput(attrs={
                'class': 'money form-control',
                'maxlength': 50,
                'placeholder': '0.000,00'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['preco'].localize = True
        self.fields['preco'].widget.is_localized = True


class EstoqueForm(forms.ModelForm):
    class Meta:
        model = Estoque
        fields = ['produto', 'qtde']
        widgets = {
            'produto': forms.HiddenInput(),
            'qtde': forms.TextInput(
                attrs={'class': 'inteiro form-control'}
            ),
        }


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['cliente', 'data_pedido', 'status']
        widgets = {
            'cliente': forms.Select(attrs={
                'class': 'form-select'
            }),
            'data_pedido': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={
                    'class': 'form-control',
                    'type': 'datetime-local'
                }
            ),
            'status': forms.Select(attrs={
                'class': 'form-select'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['data_pedido'].input_formats = [
            '%Y-%m-%dT%H:%M'
        ]


class ItemPedidoForm(forms.ModelForm):
    class Meta:
        model = ItemPedido
        fields = ['pedido', 'produto', 'qtde']
        widgets = {
            'pedido': forms.HiddenInput(),
            'produto': forms.HiddenInput(),
            'qtde': forms.TextInput(
                attrs={
                    'class': 'inteiro form-control',
                    'min': '1'
                }
            ),
        }

    def clean_qtde(self):
        qtde = self.cleaned_data['qtde']

        if qtde <= 0:
            raise forms.ValidationError(
                'A quantidade deve ser maior que zero.'
            )

        return qtde
