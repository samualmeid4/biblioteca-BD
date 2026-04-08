from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Livro
from prettytable import PrettyTable

class Command(BaseCommand):
    help = 'Consulta - Lista todos os livros cadastrados na biblioteca'

    def handle(self, *args, **kwargs):
        livros = Livro.objects.all()
        
        table = PrettyTable(['ID', 'Título', 'Autor', 'Ano', 'Gênero'])
        for l in livros:
            # Pega o nome do autor se existir, senão mostra 'Desconhecido'
            autor_nome = l.autor.nome if l.autor else 'Desconhecido'
            table.add_row([l.id, l.titulo, autor_nome, l.ano_publicacao, l.genero])
            
        self.stdout.write(self.style.SUCCESS('Lista de Livros:'))
        print(table)