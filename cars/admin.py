from django.contrib import admin
from .models import Car

class CarAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'city', 'price', 'is_featured')
    list_display_links = ('id', 'title')
    list_filter = ('city',)
    search_fields = ('title', 'city')
    list_editable = ('is_featured',)

admin.site.register(Car, CarAdmin)
# Register your models here.
