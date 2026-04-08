from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Reserva
from prettytable import PrettyTable

class Command(BaseCommand):
    help = 'Consulta 8 - Reservas de livros que atualmente estão disponíveis (sem empréstimo ativo)'

    def handle(self, *args, **kwargs):
        # Pega reservas ativas e exclui os livros que possuem empréstimo ativo (data_devolucao vazia)
        reservas = Reserva.objects.filter(status__in=['pendente', 'confirmada']).exclude(livro__emprestimo__data_devolucao__isnull=True)
        
        table = PrettyTable(['ID Reserva', 'Livro', 'Usuário que Reservou', 'Status'])
        for r in reservas:
            table.add_row([r.id, r.livro.titulo, r.usuario.nome, r.status])
            
        self.stdout.write(self.style.SUCCESS('Reservas ativas com livros prontos para retirada:'))
        print(table)