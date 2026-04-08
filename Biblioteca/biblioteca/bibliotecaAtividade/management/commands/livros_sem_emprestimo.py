from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Livro
from prettytable import PrettyTable
from datetime import datetime, timedelta
from django.utils.timezone import make_aware

class Command(BaseCommand):
    help = 'Consulta 5 - Livros não emprestados nos últimos 6 meses'

    def handle(self, *args, **kwargs):
        # Calcula a data de 6 meses atrás
        seis_meses_atras = make_aware(datetime.now() - timedelta(days=6*30))
        
        # Pega livros que NÃO tem empréstimos com data maior ou igual a 6 meses atrás
        livros = Livro.objects.exclude(emprestimo__data_emprestimo__gte=seis_meses_atras)
        
        table = PrettyTable(['ID', 'Título', 'Ano'])
        for livro in livros:
            table.add_row([livro.id, livro.titulo, livro.ano_publicacao])
            
        self.stdout.write(self.style.SUCCESS('Livros sem empréstimo nos últimos 6 meses:'))
        print(table)