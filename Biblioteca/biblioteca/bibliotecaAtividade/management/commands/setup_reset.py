from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Autor, Editora, Categoria, Livro, Usuario, Emprestimo, Reserva, Multa

class Command(BaseCommand):
    help = 'Apaga todos os registros do banco de dados (CUIDADO)'

    def handle(self, *args, **kwargs):
        # A ordem importa para não dar erro de chave estrangeira
        Multa.objects.all().delete()
        Reserva.objects.all().delete()
        Emprestimo.objects.all().delete()
        Livro.objects.all().delete()
        Usuario.objects.all().delete()
        Categoria.objects.all().delete()
        Editora.objects.all().delete()
        Autor.objects.all().delete()

        self.stdout.write(self.style.SUCCESS('Banco de dados resetado com sucesso! Todas as tabelas estão vazias.'))