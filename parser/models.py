from django.db import models

# Create your models here.
class Product(models.Model):
    full_product_name = models.CharField(max_length=200)
    color = models.CharField(max_length=100)
    storage_capacity = models.IntegerField()
    manufacturer = models.CharField(max_length=200)
    regular_price = models.DecimalField(max_digits=10, decimal_places=2)
    promotional_price = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    product_photos = models.JSONField(null=True)
    product_code = models.CharField(max_length=50)
    number_of_reviews = models.CharField(max_length=50)
    screen_diagonal = models.DecimalField(max_digits=10, decimal_places=2)
    display_resolution = models.CharField(max_length=50)
    product_specifications = models.JSONField()

    def __str__(self):
        return self.full_product_name