from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Livro, Emprestimo
from prettytable import PrettyTable

class Command(BaseCommand):
    help = 'Consulta 1 — lista livros disponíveis para empréstimo'

    def handle(self, *args, **kwargs):
        emprestados = Emprestimo.objects.filter(
            data_devolucao__isnull=True
        ).values_list('livro_id', flat=True)

        livros = Livro.objects.exclude(id__in=emprestados)

        table = PrettyTable(['ID', 'Título', 'Autor', 'Categoria'])
        for l in livros:
            table.add_row([l.id, l.titulo, l.autor.nome, l.categoria.nome])

        print(table)