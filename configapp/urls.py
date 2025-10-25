from django.urls import path
from .views import *
from .models import *


urlpatterns = [
    path('index/' , index , name='home'),
    path('add_news1/' , add_news1 , name='add_news1'),
    path('add_news2/' , add_news2 , name='add_news2'),
    path('add_news3/' , add_news3 , name='add_news3'),
    path('add_news4/' , add_news4 , name='add_news4'),
    path('add_news5/' , add_news5 , name='add_news5'),
    path('category/' , category),
    path('supplier/' , supplier),
    path('product/' , product),
    path('order/' , order),
    path('orderDetail/' , orderDetail),
]