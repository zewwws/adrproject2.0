from django.contrib import admin
from django_ckeditor_5.widgets import CKEditor5Widget
from adminsortable2.admin import SortableAdminMixin
import bleach

from servizi.models import *

admin.site.site_header = "ADR Company | Amministrazione"

class PaginaAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ['label', 'url', 'servizio']
    formfield_overrides = {
        models.TextField: {'widget': CKEditor5Widget(config_name='inline')}, 
    }
    my_order = models.PositiveIntegerField(
        default=0,
        blank=False,
        null=False,
    )

class Meta:
        ordering = ['my_order']



class ServizioAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ('title', 'created_at')
    formfield_overrides = {
        models.TextField: {'widget': CKEditor5Widget(config_name='inline')}, 
    }

    def save_model(self, request, obj, form, change):
        allowed_tags = bleach.ALLOWED_TAGS.union(['table', 'tr', 'td', 'th', 'tbody', 'p', 'br'])
        allowed_attributes = bleach.ALLOWED_ATTRIBUTES
        allowed_attributes.update({
             'table': ['style'],
             'p': ['style'],
             'br': ['style'],
             'body': ['style'],
             'th': ['style'],
             'td': ['style'],
        })

        obj.contenuto = bleach.clean(obj.contenuto, tags=allowed_tags, strip=True)
        super().save_model(request, obj, form, change)


class Footer_Page_Admin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ['title', 'slug', 'menu']
    formfield_overrides = {
        models.TextField: {'widget': CKEditor5Widget(config_name='inline')}, 
    }
    my_order = models.PositiveIntegerField(
        default=0,
        blank=False,
        null=False,
    )

class Meta:
        ordering = ['my_order']




# Register your models here.
admin.site.register(Pagina, PaginaAdmin)
admin.site.register(Servizio, ServizioAdmin)
admin.site.register(Footer_Page, Footer_Page_Admin)



