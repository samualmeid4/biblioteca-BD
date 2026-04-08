from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Livro, Usuario, Emprestimo

class Command(BaseCommand):
    help = 'Registra um novo empréstimo'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('--- Novo Empréstimo ---'))
        livro_id = input('Digite o ID do livro: ')
        usuario_id = input('Digite o ID do usuário: ')

        try:
            livro = Livro.objects.get(id=livro_id)
            usuario = Usuario.objects.get(id=usuario_id)
            
            # Verifica se o livro já está emprestado (sem data de devolução)
            if Emprestimo.objects.filter(livro=livro, data_devolucao__isnull=True).exists():
                self.stdout.write(self.style.ERROR(f'Erro: O livro "{livro.titulo}" já está emprestado e ainda não foi devolvido.'))
                return

            emprestimo = Emprestimo.objects.create(livro=livro, usuario=usuario)
            self.stdout.write(self.style.SUCCESS(f'Sucesso! Livro "{livro.titulo}" emprestado para "{usuario.nome}".'))
        except Livro.DoesNotExist:
            self.stdout.write(self.style.ERROR('Erro: Livro não encontrado.'))
        except Usuario.DoesNotExist:
            self.stdout.write(self.style.ERROR('Erro: Usuário não encontrado.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Erro inesperado: {e}'))