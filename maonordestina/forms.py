from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario
from datetime import date
import re

class CadastroForm(UserCreationForm):
    confirmar_senha = forms.CharField(
        widget=forms.PasswordInput(),
        label="Confirmar Senha"
    )

    class Meta:
        model = Usuario
        fields = [
            'first_name', 'last_name', 'cpf', 'data_nascimento',
            'email', 'tipo_usuario', 'password1', 'confirmar_senha'
        ]
        labels = {
            'first_name': 'Nome',
            'last_name': 'Sobrenome',
            'cpf': 'CPF',
            'data_nascimento': 'Data de Nascimento',
            'email': 'E-mail',
            'tipo_usuario': 'Tipo de Usuário',
            'password1': 'Senha',
        }

    def clean_first_name(self):
        nome = self.cleaned_data.get('first_name')
        if len(nome) < 3:
            raise forms.ValidationError("O nome deve ter no mínimo 3 caracteres.")
        if not re.match(r'^[A-Za-zÀ-ÿ\s]+$', nome):
            raise forms.ValidationError("O nome deve conter apenas letras e espaços.")
        return nome

    def clean_cpf(self):
        cpf = self.cleaned_data.get('cpf')
        cpf_numeros = re.sub(r'\D', '', cpf)
        if not self.validar_cpf(cpf_numeros):
            raise forms.ValidationError("CPF inválido.")
        return cpf

    def clean_data_nascimento(self):
        data = self.cleaned_data.get('data_nascimento')
        if data and data > date.today():
            raise forms.ValidationError("A data de nascimento não pode ser futura.")
        return data

    def clean(self):
        cleaned_data = super().clean()
        senha1 = cleaned_data.get("password1")
        senha2 = cleaned_data.get("confirmar_senha")
        if senha1 and senha2 and senha1 != senha2:
            self.add_error("confirmar_senha", "As senhas não coincidem.")
        return cleaned_data

    def validar_cpf(self, cpf):
        if len(cpf) != 11 or cpf == cpf[0] * 11:
            return False
        for i in range(9, 11):
            soma = sum(int(cpf[num]) * ((i + 1) - num) for num in range(i))
            digito = ((soma * 10) % 11) % 10
            if digito != int(cpf[i]):
                return False
        return True
