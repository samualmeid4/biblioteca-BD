from django.core.management.base import BaseCommand
from django.bibliotecaAtividade.management import call_command
from core.utils import mensagem_ok, mensagem_erro


class Command(BaseCommand):
    help = 'Cria todas as tabelas no banco de dados (DDL)'

    def handle(self, *args, **kwargs):
        try:
            call_command('migrate', '--run-syncdb', verbosity=0)
            mensagem_ok('Tabelas criadas com sucesso!')
        except Exception as e:
            mensagem_erro(f'Erro ao criar tabelas: {e}')