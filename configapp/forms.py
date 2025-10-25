from django import forms
from .models import *
import re 
from django.core.exceptions import ValidationError
from datetime import date


class CategoryForm(forms.Form):
    category_name = forms.CharField( label='Category name',max_length=100,widget=forms.TextInput(attrs={'class' : 'form-control'}))
    desciption = forms.CharField(label='Description', required=False, widget=forms.Textarea(attrs={'class' : 'form-control' , 'rows' : 4}))
    picture = forms.ImageField(label='Picture' , required=False)


class SupplierForm(forms.Form):
    company_name = forms.CharField(label='Company name', widget=forms.TextInput(attrs={'class':'form-control'}))
    contact_name = forms.CharField(label='Contact name', required=False, widget=forms.TextInput(attrs={'class' : 'form-control'}))
    contact_title = forms.CharField(label='Contact title', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    address = forms.CharField(label='Address', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    city = forms.CharField(label='City', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    region = forms.CharField(label='Region', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    postal_code = forms.CharField(label='Postal code', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    country = forms.CharField(label='Country', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    phone = forms.CharField(label='Phone', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    fax = forms.CharField(label='Fax', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    homepage = forms.CharField(label='Homepage', required=False, widget=forms.Textarea(attrs={'class':'form-control', 'rows':3}))


class OrderDetailForm(forms.Form):
    order = forms.ModelChoiceField(label= 'Order' , queryset=Order.objects.all() , widget=forms.Select(attrs={'class':'form-control'}))
    product = forms.ModelChoiceField(label='Product' , queryset=Product.objects.all() , widget=forms.Select(attrs={'class':'form-control'}))
    unit_price = forms.DecimalField(label='Unit price' , max_digits=10 , decimal_places=2 , widget=forms.NumberInput(attrs={'class':'form-control'}))
    quantity = forms.IntegerField(label='Quantity' , widget=forms.NumberInput(attrs={'class':'form-control'}))
    discount = forms.FloatField(label='Discount' , initial=0.0 , widget=forms.NumberInput(attrs={'class':'form-control'}))

class ProductForm(forms.Form):
    product_name = forms.CharField(label='Product name' , widget=forms.TextInput(attrs={'class' : 'form-control'}))
    supplier = forms.ModelChoiceField(label='Supplier' , queryset=Supplier.objects.all() , widget=forms.Select(attrs={'class' : 'form-control'}))
    category = forms.ModelChoiceField(label='Category' , queryset=Category.objects.all() , widget=forms.Select(attrs={'class' : 'form-control'}))
    quantity_per_unit = forms.CharField(label='Quantity per unit' , required=False , widget=forms.TextInput(attrs={'class' : 'form-control'}))
    unit_price = forms.DecimalField(label='Unit price' , max_digits=10 , decimal_places=2 , widget=forms.NumberInput(attrs={'class' : 'form-control'}))
    units_on_order = forms.IntegerField(label='Units on order' , initial=0 , widget=forms.NumberInput(attrs={'class' : 'form-control'}))
    units_in_stock = forms.IntegerField(label='Units in stock' , initial=0 , widget=forms.NumberInput(attrs={'class' : 'form-control'}))
    reorder_level = forms.IntegerField(label='Reorder level' , initial=0 , widget=forms.NumberInput(attrs={'class' : 'form-control'}))
    discontinued = forms.BooleanField(label='Discontinued' , required=False , initial=False)

class OrderForm(forms.Form):
    customer = forms.CharField(label='Customer', widget=forms.TextInput(attrs={'class' : 'form-control'}))
    employee = forms.CharField(label='Employee', required=False, widget=forms.TextInput(attrs={'class' : 'form-control'}))
    order_date = forms.DateField(label='Order date', required=False, widget=forms.DateInput(attrs={'class':'form-control', 'type':'date'}))
    required_date = forms.DateField(label='Required date', required=False, widget=forms.DateInput(attrs={'class':'form-control', 'type':'date'}))
    shipped_date = forms.DateField(label='Shipped date', required=False, widget=forms.DateInput(attrs={'class':'form-control', 'type':'date'}))
    ship_via = forms.CharField(label='Ship via', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    freight = forms.DecimalField(label='Freight', required=False, max_digits=10, decimal_places=2, widget=forms.NumberInput(attrs={'class':'form-control'}))
    ship_name = forms.CharField(label='Ship name', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    ship_address = forms.CharField(label='Ship address', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    ship_city = forms.CharField(label='Ship city', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    ship_region = forms.CharField(label='Ship region', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    ship_postal_code = forms.CharField(label='Ship postal code', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
    ship_country = forms.CharField(label='Ship country', required=False, widget=forms.TextInput(attrs={'class':'form-control'}))
