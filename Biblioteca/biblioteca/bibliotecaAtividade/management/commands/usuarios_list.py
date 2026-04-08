from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Usuario
from prettytable import PrettyTable

class Command(BaseCommand):
    help = 'Lista todos os usuários cadastrados'

    def handle(self, *args, **kwargs):
        usuarios = Usuario.objects.all()
        
        table = PrettyTable(['ID', 'Nome', 'E-mail', 'Data de Registro'])
        for u in usuarios:
            table.add_row([u.id, u.nome, u.email, u.data_registro.strftime('%d/%m/%Y')])
            
        self.stdout.write(self.style.SUCCESS('Lista de Usuários:'))
        print(table)