
from django.contrib import admin
from .models import CartItem

# Register your models here.

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):

    list_display = ('id','user','medicine','quantity','created_at',)

    list_filter = ('created_at',)

    search_fields = ('user__username','medicine__name',)