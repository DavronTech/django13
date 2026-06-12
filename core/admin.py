from django.contrib import admin
from .models import Ot, Mebel


@admin.register(Ot)
class OtAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'color')
    search_fields = ('name', 'color')
    list_filter = ('color',)


@admin.register(Mebel)
class MebelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price')
    search_fields = ('name',)
    list_filter = ('price',)