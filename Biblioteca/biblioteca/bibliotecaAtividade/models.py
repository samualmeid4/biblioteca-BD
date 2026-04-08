from django.db import models

# Create your models here.

class Autor(models.Model):
    nome = models.CharField(max_length=100)
    data_nascimento = models.DateField(null=True)
    nacionalidade = models.CharField(max_length=50)

    def __str__(self):
        return self.nome

class Editora(models.Model):
    nome = models.CharField(max_length=100)
    endereco = models.TextField()

    def __str__(self):
        return self.nome

class Categoria(models.Model):
    nome = models.CharField(max_length=50)
    descricao = models.TextField()

    def __str__(self):
        return self.nome

class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    ano_publicacao = models.IntegerField()
    genero = models.CharField(max_length=50)
    autor = models.ForeignKey(Autor, on_delete=models.SET_NULL, null=True)
    editora = models.ForeignKey(Editora, on_delete=models.SET_NULL, null=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        # Corrigido: self.nome para self.titulo
        return self.titulo

class Usuario(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    data_registro = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nome

class Emprestimo(models.Model):
    livro = models.ForeignKey(Livro, on_delete=models.CASCADE)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    data_emprestimo = models.DateField(auto_now_add=True)
    data_devolucao = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.livro.titulo} - {self.usuario.nome}"

class Reserva(models.Model):
    STATUS = [('pendente','Pendente'),('confirmada','Confirmada'),('cancelada','Cancelada')]
    livro = models.ForeignKey(Livro, on_delete=models.CASCADE)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    data_reserva = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS, default='pendente')

    def __str__(self):
        return f"Reserva: {self.livro.titulo} para {self.usuario.nome}"

class Multa(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_aplicacao = models.DateField(auto_now_add=True)
    data_pagamento = models.DateField(null=True, blank=True)

    # Corrigido: Adicionado o def __str__(self): e alterado Usuario para usuario
    def __str__(self):
        return f"Multa de {self.usuario.nome} - R${self.valor}"