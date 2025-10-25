from django.db import models

# Create your models here.


class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=100)
    desciption = models.TextField(blank=True, null=True)
    picture = models.ImageField(upload_to='categories/', blank=True, null=True)

    def __str__(self):
        return self.category_name 

    

class Supplier(models.Model):
    supplier_id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=100)
    contact_name = models.CharField(max_length=100 , blank=True , null=True)
    contact_title = models.CharField(max_length=100 , blank=True , null=True)
    address = models.CharField(max_length=200 , blank=True , null=True)
    city = models.CharField(max_length=100 , blank=True , null=True)
    region = models.CharField(max_length=100 , blank=True , null=True)
    postal_code = models.CharField(max_length=20 , blank=True , null=True)
    country = models.CharField(max_length=100 , blank=True , null=True)
    phone = models.CharField(max_length=50 , blank=True ,null=True)
    fax = models.CharField(max_length=50 , blank=True , null=True)
    homepage = models.TextField(blank=True , null=True)

    def __str__(self):
        return self.company_name
    

class Product(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=100)
    supplier = models.ForeignKey(Supplier , on_delete=models.CASCADE)
    category = models.ForeignKey(Category , on_delete=models.CASCADE)
    quantity_per_unit = models.CharField(max_length=50 , blank=True , null=True)
    unit_price = models.DecimalField(max_digits=10 , decimal_places=2)
    units_on_order = models.IntegerField(default=0)
    units_in_stock = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=0)
    discontinued = models.BooleanField(default=False)

    def __str__(self):
        return self.product_name
    

class Order(models.Model):
    order_id = models.AutoField(primary_key=True)
    customer = models.CharField(max_length=100)
    employee = models.CharField(max_length=100 , blank=True , null=True)
    order_date = models.DateField(blank=True , null=True)
    required_date = models.DateField(blank=True , null=True)
    shipped_date = models.DateField(blank=True , null=True)
    ship_via = models.CharField(max_length=100 , blank=True , null=True)
    freight = models.DecimalField(max_digits=10 , decimal_places=2 , default=0)
    ship_name = models.CharField(max_length=100, blank=True , null=True)
    ship_address = models.CharField(max_length=200 ,blank=True , null=True )
    ship_city = models.CharField(max_length=100 , blank=True , null=True)
    ship_region = models.CharField(max_length=100 , blank=True , null=True)
    ship_postal_code = models.CharField(max_length=20 , blank=True , null=True)
    ship_country = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return str(self.order_id)
    


class OrderDetail(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    discount = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.product.product_name} - {self.quantity}"

