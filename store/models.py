from django.db import models
from django.contrib.auth.models import User
# O user importado aqui é uma tabela no banco de dados

"""3 tabelas distintas no DB

category - atributo -> name
store - atributo -> title, store_name_slug, price,cover
author - 

author não foi necessário criar uma classe para ele porque eu estou utilizndo 
usuário importado de django.contrib.auth.models import User"""

# classe categoria que é relacionada com a classe store e tem chave estrangeira na store
class Category(models.Model):
    name = models.CharField (max_length=50)

    # metodo de exibição para exibir o nome da categoria
    def __str__(self):
        return self.name
    
# author é relacionado na tabela store como chave estrangeira

# blank True permite que o campo possa ser deixado vazio
# blank False exige que o campo seja marcado
"""
cor = models.TextChoices('green', 'blue')
cor_select = models.CharField(max_length=10,choices=cor)
"""

""" Não é necessário expecificar chave primaria porque o django adiciona automaticamente
se quiser fazer manualmente pode com paramêtro no 
campo: id = models.IntField(primary_key = True)

Campo deve ser único na tabela

id = models.BigIntegerField(primary_key=True) """

# Esse verbose_name = "titulo" dentro dos parametros de title serve como detalhe do campo
# Não utilizar letra maiúsculas no verbose name
class Store(models.Model):
    title = models.CharField(verbose_name="titulo" ,max_length=50, blank=False)
    store_name = models.CharField(max_length=20, blank=False)
    slug = models.SlugField()
    price = models.FloatField(blank=False)
    cover = models.ImageField(upload_to = 'store/covers/%Y/%M/%d/', blank = False, default='')
    is_published = models.BooleanField(default=False)
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True)

    author = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True
    )

    # metodo de exibição para exibir o titulo do produto
    def __str__(self):
        return self.title
    
