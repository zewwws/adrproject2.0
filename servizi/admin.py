from django.contrib import admin
from ckeditor.widgets import CKEditorWidget
from adminsortable2.admin import SortableAdminMixin
from django.utils.html import strip_tags, format_html
import bleach

from servizi.models import *

admin.site.site_header = "ADR Company | Amministrazione"
# admin.site.site_title = "ADR Company | Amministrazione"
# admin.site.index_title = "Benvenuto nell'area di amministrazione" 


class PaginaAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ['label', 'url', 'servizio']
    formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget},
    }
    my_order = models.PositiveIntegerField(
        default=0,
        blank=False,
        null=False,
    )

class Meta:
        ordering = ['my_order']





class ProfessionistaAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ['last_name','first_name','image_preview' ]

    # New image field configuration
    readonly_fields = ('image_preview',)
 

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height:200px;max-width:200px" />', obj.image.url)
        else:
            return 'No Image'
        
        
    image_preview.short_description = 'Image Preview'
    image_preview.allow_tags = True

    formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget},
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
        models.TextField: {'widget': CKEditorWidget},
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
        models.TextField: {'widget': CKEditorWidget},
    }
    my_order = models.PositiveIntegerField(
        default=0,
        blank=False,
        null=False,
    )

class Meta:
        ordering = ['my_order']




class Sede_Admin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ['short_title','title', 'image_preview', ]
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'short_title']

    # New image field configuration
    readonly_fields = ('image_preview',)
    fieldsets = [
        ('Sede Information', {'fields': ['title', 'short_title', 'address', 'tel', 'my_order', 'slug']}),
        ('Image', {'fields': ['image', 'image_preview']}),
    ]


    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height:200px;max-width:200px" />', obj.image.url)
        else:
            return 'No Image'
        
        
    image_preview.short_description = 'Image Preview'
    image_preview.allow_tags = True


    formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget},
    }
    my_order = models.PositiveIntegerField(
        default=0,
        blank=False,
        null=False,
    )

class Meta:
        ordering = ['my_order']







class ModulisticaAdmin(admin.ModelAdmin):
    list_display = ('file_title', 'file_type', 'display_documento_preview')

    def display_documento_preview(self, obj):
        if obj.documento:
            return format_html('<a href="{}" target="_blank"><img src="{}" width="50" height="50" /></a>',
                               obj.documento.url, '/static/imgs/pdf.png')  # Replace '/static/admin/img/pdf.png' with the path to your PDF icon
        return "No document"

    display_documento_preview.short_description = 'Preview'











# Register your models here.
admin.site.register(Pagina, PaginaAdmin)
admin.site.register(Servizio, ServizioAdmin)
admin.site.register(Footer_Page, Footer_Page_Admin)
admin.site.register(Sede, Sede_Admin)
admin.site.register(Modulistica, ModulisticaAdmin)
admin.site.register(Professionista, ProfessionistaAdmin)
admin.site.register(Materia)




