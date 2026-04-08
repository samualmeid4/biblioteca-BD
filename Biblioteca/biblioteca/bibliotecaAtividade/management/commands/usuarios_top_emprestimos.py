from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Usuario
from django.db.models import Count
from prettytable import PrettyTable

class Command(BaseCommand):
    help = 'Consulta 2 - Usuários que mais solicitaram empréstimos'

    def handle(self, *args, **kwargs):
        # Conta os empréstimos por usuário e ordena do maior para o menor
        usuarios = Usuario.objects.annotate(total_emprestimos=Count('emprestimo')).order_by('-total_emprestimos')
        
        table = PrettyTable(['ID', 'Nome', 'Total de Empréstimos'])
        for u in usuarios:
            # Mostra apenas usuários que tem pelo menos 1 empréstimo
            if u.total_emprestimos > 0:
                table.add_row([u.id, u.nome, u.total_emprestimos])
            
        self.stdout.write(self.style.SUCCESS('Top Usuários por Empréstimo:'))
        print(table)