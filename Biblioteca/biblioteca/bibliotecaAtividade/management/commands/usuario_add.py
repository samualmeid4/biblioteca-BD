from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Usuario

class Command(BaseCommand):
    help = 'Cadastra um novo usuário de forma interativa'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('--- Cadastro de Novo Usuário ---'))
        nome = input('Digite o nome do usuário: ')
        email = input('Digite o e-mail do usuário: ')

        try:
            usuario = Usuario.objects.create(nome=nome, email=email)
            self.stdout.write(self.style.SUCCESS(f'Sucesso! Usuário "{usuario.nome}" cadastrado com ID {usuario.id}.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Erro ao cadastrar usuário (verifique se o e-mail já existe): {e}'))