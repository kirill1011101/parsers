from django.contrib import admin
from .models import Product

# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'full_product_name',
        'color',
        'storage_capacity',
        'manufacturer',
        'regular_price',
        'promotional_price',
        # 'product_photos',
        'product_code',
        'number_of_reviews',
        'screen_diagonal',
        'display_resolution',
        # 'product_specifications',
    )