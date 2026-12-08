from django.shortcuts import render
from utils.store.factory import make_shopp
from store.models import Store,Category

"""
como filtrar o id da categoria ? apartir de store posso acessar campos dentro de category
como o campo é uma chave estrangeira utiliza-se dentro de filter->category dunder id -> recebe
o que eu quero de dentro da categoria no caso o category id
(category__id = category_id)
"""

# Create your views here.
def home(request):
    stores = Store.objects.filter(
        is_published = True
    ).order_by('-id')
    return render(request, 'store/pages/index.html', status=200, context={
        'stores': stores,
    })

def category(request, category_id):
    stores = Store.objects.filter(
        category__id=category_id, is_published = True
    ).order_by('-id')
    return render(request, 'store/pages/category.html', status=200, context={
        'stores': stores,
    })

def category_general(request):
    category_general = Category.objects.all()
    return render(request, 'store/pages/category-general.html',context={
        'category_general': category_general,}
    )

def store(request, id):
    return render(request, 'store/pages/shop-view.html', status=200, context={
        'store': make_shopp(),
        'is_shopp_page': True,
    })