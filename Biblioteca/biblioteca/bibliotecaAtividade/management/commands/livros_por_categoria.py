from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Categoria
from django.db.models import Count
from prettytable import PrettyTable

class Command(BaseCommand):
    help = 'Consulta 10 - Lista agrupada de livros por categoria'

    def handle(self, *args, **kwargs):
        # Conta quantos livros existem dentro de cada categoria
        categorias = Categoria.objects.annotate(total_livros=Count('livro'))
        
        table = PrettyTable(['Categoria', 'Total de Livros'])
        for cat in categorias:
            table.add_row([cat.nome, cat.total_livros])
            
        self.stdout.write(self.style.SUCCESS('Livros por Categoria:'))
        print(table)