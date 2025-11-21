from django.contrib import admin
from .models import Sede

@admin.register(Sede)
class SedeAdmin(admin.ModelAdmin):
    list_display = ('name', 'short_name', 'tel', 'my_order')  # columns in admin list view
    list_editable = ('my_order',)                             # allow ordering inline
    search_fields = ('name', 'short_name', 'tel', 'address') # search box in admin
    prepopulated_fields = {'slug': ('name',)}                # auto-fill slug from name
    ordering = ('my_order',)