from django.contrib import admin
from .models import Article, Customer, Invoice
# Register your models here.

@admin.register(Customer)
class AdminCustomer(admin.ModelAdmin):
    list_display = ["name", "email", "phone", "adress", "sex", "age", "city", "zip_code"]

@admin.register(Invoice)
class AdminInvoice(admin.ModelAdmin):
    list_display = ["customer", "save_by", "invoice_date_time", "total", "last_updated_date", "paid", "invoice_type"]

@admin.register(Article)
class AdminArticle(admin.ModelAdmin):
    pass