from django.contrib import admin
from .models import Restaurant, Review


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'food_type',
        'price_range',
        'halal_verified',
    )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        'restaurant',
        'rating',
        'comment',
        'created_at',
    )