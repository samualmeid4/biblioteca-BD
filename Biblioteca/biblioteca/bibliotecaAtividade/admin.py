from django.contrib import admin
from .models import Autor, Editora, Categoria, Livro, Usuario, Emprestimo, Reserva, Multa

# Register your models here.

# Registrando os modelos para aparecerem no Django Admin
admin.site.register(Autor)
admin.site.register(Editora)
admin.site.register(Categoria)
admin.site.register(Livro)
admin.site.register(Usuario)
admin.site.register(Emprestimo)
admin.site.register(Reserva)
admin.site.register(Multa)