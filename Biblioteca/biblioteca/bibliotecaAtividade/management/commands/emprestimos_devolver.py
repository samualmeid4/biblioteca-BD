from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Emprestimo
from django.utils import timezone

class Command(BaseCommand):
    help = 'Registra a devolução de um livro'

    def handle(self, *args, **kwargs):
        emprestimo_id = input('Digite o ID do Empréstimo que será devolvido: ')

        try:
            emprestimo = Emprestimo.objects.get(id=emprestimo_id)
            if emprestimo.data_devolucao:
                self.stdout.write(self.style.WARNING('Este empréstimo já foi devolvido anteriormente!'))
                return
            
            emprestimo.data_devolucao = timezone.now().date()
            emprestimo.save()
            self.stdout.write(self.style.SUCCESS(f'Sucesso! O livro "{emprestimo.livro.titulo}" foi devolvido.'))
        except Emprestimo.DoesNotExist:
            self.stdout.write(self.style.ERROR('Erro: Empréstimo não encontrado.'))