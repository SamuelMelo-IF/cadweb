from datetime import date
from django import forms
from .models import Cliente


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nome', 'cpf', 'datanasc']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome'}),
            'cpf': forms.TextInput(attrs={'class': 'cpf form-control', 'placeholder': 'C.P.F'}),
            'datanasc': forms.DateInput(
                attrs={'class': 'data form-control', 'placeholder': 'Data de Nascimento'},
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