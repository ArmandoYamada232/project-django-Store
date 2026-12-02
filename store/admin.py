from django.contrib import admin
from .models import Category, store

# Register your models here.

"""Criar um classe para a área administrativa que herda de admin.ModelAdmin da para configurar

fazer o import de Category que está em Models

criar o admin.site.register(Category, CategoryAdmin)
Category vem de models
CategoryAdmin vem da classe criada no models admin"""

class CategoryAdmin(admin.ModelAdmin):
    pass

@admin.register(store)
class StoreAdmin(admin.ModelAdmin):
    pass

admin.site.register(Category, CategoryAdmin)
