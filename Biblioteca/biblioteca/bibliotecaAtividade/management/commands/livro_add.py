from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Livro, Autor, Editora, Categoria

class Command(BaseCommand):
    help = 'Cadastra um novo livro de forma interativa'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('--- Cadastro de Novo Livro ---'))
        titulo = input('Título do livro: ')
        ano = input('Ano de publicação: ')
        genero = input('Gênero: ')

        # Pegando o primeiro autor, editora e categoria do banco para simplificar o cadastro
        # Em um sistema real complexo, você listaria os IDs para o usuário escolher
        autor = Autor.objects.first()
        editora = Editora.objects.first()
        categoria = Categoria.objects.first()

        try:
            livro = Livro.objects.create(
                titulo=titulo, 
                ano_publicacao=ano, 
                genero=genero,
                autor=autor,
                editora=editora,
                categoria=categoria
            )
            self.stdout.write(self.style.SUCCESS(f'Sucesso! Livro "{livro.titulo}" cadastrado com ID {livro.id}.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Erro ao cadastrar o livro: {e}'))