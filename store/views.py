from django.shortcuts import render
from utils.store.factory import make_shopp
from store.models import Store

# Create your views here.
def home(request):
    stores = Store.objects.all().order_by('-id')
    return render(request, 'store/pages/index.html', status=200, context={
        'stores': stores,
    })

def store(request, id):
    return render(request, 'store/pages/shop-view.html', status=200, context={
        'store': make_shopp(),
        'is_shopp_page': True,
    })