from django.db import models

# Create your models here.
class Products(models.Model):
    Product_id=models.IntegerField(primary_key=True)
    Product_name=models.CharField(max_length=60)
    Product_cost=models.IntegerField()