from django.core.management.base import BaseCommand
from bibliotecaAtividade.models import Multa
from django.utils import timezone

class Command(BaseCommand):
    help = 'Registra o pagamento de uma multa'

    def handle(self, *args, **kwargs):
        multa_id = input('Digite o ID da Multa que está sendo paga: ')

        try:
            multa = Multa.objects.get(id=multa_id)
            if multa.data_pagamento:
                self.stdout.write(self.style.WARNING('Esta multa já está paga!'))
                return
            
            multa.data_pagamento = timezone.now().date()
            multa.save()
            self.stdout.write(self.style.SUCCESS(f'Sucesso! Multa de R${multa.valor} do usuário "{multa.usuario.nome}" foi paga.'))
        except Multa.DoesNotExist:
            self.stdout.write(self.style.ERROR('Erro: Multa não encontrada.'))