from django.db import models

# Create your models here.
class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

def __str__(self):
    return f'{self.name} {self.email}'

class product(models.Model):
    title = models.CharField(max_length=100)
    price  = models.DecimalField(max_digits=10,decimal_places=2)
    description = models.TextField()
    stock = models.PositiveBigIntegerField()
    thumbnail = models.URLField(max_length=500)

def __str__(self):
    return f'{self.title}, {self.price}, {self.stock}'

class Orders(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)
    product = models.ForeignKey(product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    ordered_at = models.DateTimeField(auto_now_add=True)



