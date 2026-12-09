
from django.contrib import admin
from .models import Address

# Register your models here.

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):

    list_display = ('id','user','full_name','phone','city','state','pincode','is_default')

    list_filter = ('state','city', 'is_default')

    search_fields = ('full_name','phone','city','pincode')