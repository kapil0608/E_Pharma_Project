from django.contrib import admin
from .models import Category, Medicine

# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('id','name','category','manufacturer','price','stock','expiry_date','prescription_required')

    list_filter = ('category','prescription_required')

    search_fields = ('name','manufacturer')