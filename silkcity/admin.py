from django.contrib import admin
from .models import Industry, Product, Client, Career, Query

@admin.register(Industry)
class IndustryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    list_editable = ['order']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'cas_number', 'is_featured', 'order']
    list_filter = ['category', 'is_featured']
    search_fields = ['name', 'cas_number']
    list_editable = ['is_featured', 'order']

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    list_editable = ['order']

@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'email']
    readonly_fields = ['created_at']

@admin.register(Query)
class QueryAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'subject', 'created_at']
    list_filter = ['created_at']
    search_fields = ['full_name', 'email', 'subject']
    readonly_fields = ['created_at']