from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from .forms import *


def index(request):
    context = {
        'category': Category.objects.all(),
        'supplier': Supplier.objects.all(),
        'product': Product.objects.all(),
        'order': Order.objects.all(),
        'order_detail': OrderDetail.objects.all(),
    }
    return render(request, 'index.html', context)



def add_news1(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            Category.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = CategoryForm()
    
    return render(request, 'Category_add_news.html', {'form': form})


def add_news2(request):
    if request.method == 'POST':
        form = SupplierForm(request.POST, request.FILES)
        if form.is_valid():
            Supplier.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = SupplierForm()

    return render(request, 'Supplier_add_news.html', {'form': form})



def add_news3(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            Product.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = ProductForm()

    return render(request, 'Product_add_news.html', {'form': form})



def add_news4(request):
    if request.method == 'POST':
        form = OrderForm(request.POST, request.FILES)
        if form.is_valid():
            Order.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = OrderForm()

    return render(request, 'Order_add_news.html', {'form': form})



def add_news5(request):
    if request.method == 'POST':
        form = OrderDetailForm(request.POST, request.FILES)
        if form.is_valid():
            OrderDetail.objects.create(**form.cleaned_data)
            return redirect('home')
    else:
        form = OrderDetailForm()

    return render(request, 'OrderDetail_add_news.html', {'form': form})



def category(request):
    cate = Category.objects.all()
    return render(request, 'Category.html', {'category': cate})

def supplier(request):
    sup = Supplier.objects.all()
    return render(request, 'Supplier.html', {'supplier': sup})

def product(request):
    pro = Product.objects.all()
    return render(request, 'Product.html', {'product': pro})

def order(request):
    ord = Order.objects.all()
    return render(request, 'Order.html', {'order': ord})

def orderDetail(request):
    orde = OrderDetail.objects.all()
    return render(request, 'OrderDetail.html', {'order_detail': orde})
