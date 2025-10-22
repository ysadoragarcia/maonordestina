from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

class Usuario(AbstractUser):
    TIPOS_USUARIO = [
        ('cliente', 'Cliente'),
        ('vendedor', 'Vendedor'),
    ]

    cpf = models.CharField(
        max_length=14,
        unique=True,
        validators=[RegexValidator(r'^\d{3}\.\d{3}\.\d{3}\-\d{2}$', 'Formato inválido. Use XXX.XXX.XXX-XX.')]
    )
    data_nascimento = models.DateField(null=True, blank=True)
    telefone = models.CharField(max_length=15, blank=True)
    tipo_usuario = models.CharField(max_length=10, choices=TIPOS_USUARIO, default='cliente')

    def __str__(self):
        return f"{self.get_full_name()} ({self.get_tipo_usuario_display()})"
