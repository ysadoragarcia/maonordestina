from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CadastroForm

def cadastro(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Cadastro realizado com sucesso! Faça login para continuar.")
            return redirect('login')
        else:
            messages.error(request, "Por favor, corrija os erros abaixo.")
    else:
        form = CadastroForm()
    return render(request, 'cadastro.html', {'form': form})
