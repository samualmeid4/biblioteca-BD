from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Multa
from prettytable import PrettyTable

class Command(BaseCommand):
    help = 'Consulta - Lista todas as multas que ainda não foram pagas'

    def handle(self, *args, **kwargs):
        # Filtra multas onde a data_pagamento é nula
        multas = Multa.objects.filter(data_pagamento__isnull=True)
        
        table = PrettyTable(['ID', 'Usuário', 'Valor (R$)', 'Data da Aplicação'])
        for m in multas:
            table.add_row([m.id, m.usuario.nome, m.valor, m.data_aplicacao.strftime('%d/%m/%Y')])
            
        self.stdout.write(self.style.WARNING('Multas Pendentes:'))
        print(table)