from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Livro, Usuario, Reserva

class Command(BaseCommand):
    help = 'Cria uma nova reserva para um livro'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('--- Nova Reserva ---'))
        livro_id = input('Digite o ID do livro: ')
        usuario_id = input('Digite o ID do usuário: ')

        try:
            livro = Livro.objects.get(id=livro_id)
            usuario = Usuario.objects.get(id=usuario_id)
            
            reserva = Reserva.objects.create(livro=livro, usuario=usuario)
            self.stdout.write(self.style.SUCCESS(f'Sucesso! O livro "{livro.titulo}" foi reservado para "{usuario.nome}".'))
        except Livro.DoesNotExist:
            self.stdout.write(self.style.ERROR('Erro: Livro não encontrado.'))
        except Usuario.DoesNotExist:
            self.stdout.write(self.style.ERROR('Erro: Usuário não encontrado.'))