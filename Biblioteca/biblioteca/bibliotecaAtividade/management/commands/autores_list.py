from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Autor
from prettytable import PrettyTable

class Command(BaseCommand):
    help = 'Lista todos os autores cadastrados na biblioteca'

    def handle(self, *args, **kwargs):
        autores = Autor.objects.all()
        
        table = PrettyTable(['ID', 'Nome', 'Nacionalidade', 'Data de Nascimento'])
        for a in autores:
            # Verifica se a data de nascimento existe para não dar erro ao formatar
            nascimento = a.data_nascimento.strftime('%d/%m/%Y') if a.data_nascimento else 'Não informada'
            table.add_row([a.id, a.nome, a.nacionalidade, nascimento])
            
        self.stdout.write(self.style.SUCCESS('Lista de Autores:'))
        print(table)