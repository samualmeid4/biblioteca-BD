from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Autor, Categoria, Editora, Livro, Usuario
from datetime import date

class Command(BaseCommand):
    help = 'Popula o banco com dados iniciais de teste'

    def handle(self, *args, **kwargs):
        # Cria Autor
        autor, _ = Autor.objects.get_or_create(nome='J.R.R. Tolkien', nacionalidade='Britânico')
        
        # Cria Categoria
        categoria, _ = Categoria.objects.get_or_create(nome='Fantasia', descricao='Mundos mágicos e aventuras.')
        
        # Cria Editora
        editora, _ = Editora.objects.get_or_create(nome='HarperCollins', endereco='Londres, UK')
        
        # Cria Livro
        Livro.objects.get_or_create(
            titulo='O Senhor dos Anéis',
            ano_publicacao=1954,
            genero='Fantasia Épica',
            autor=autor,
            editora=editora,
            categoria=categoria
        )
        
        # Cria Usuário
        Usuario.objects.get_or_create(nome='Samuel', email='samuel@teste.com')

        self.stdout.write(self.style.SUCCESS('Dados de teste criados com sucesso!'))