from django.db import models
from django.utils.text import slugify

# Create your models here.


class Servizio(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200, default='No subtitle')
    image_servizi = models.ImageField( upload_to='servizi_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField("url", default="", null=False)
    contenuto = models.TextField(null=True, blank=True)
    my_order = models.PositiveIntegerField("ordina", default=0, blank=False, null=False)
  
    def __str__(self):
        return self.title
    
    def get_pages(self):
        return self.pages()
    

    class Meta:
        verbose_name = "Servizio"
        verbose_name_plural = "Servizi"
        ordering = ['my_order']



class Pagina(models.Model):
    label = models.CharField("Titolo della pagina", max_length=200)
    servizio = models.ForeignKey(Servizio, null=True,  blank=True, on_delete=models.CASCADE, related_name='pages')
    url = models.CharField(max_length=100)
    contenuto = models.TextField(null=True, blank=True)
    my_order = models.PositiveIntegerField("ordina", default=0, blank=False, null=False,)

    def __str__(self):
        return f"{self.label} - {self.url}" 
    
    class Meta:
        verbose_name = "Pagina"
        verbose_name_plural = "Pagine"
        ordering = ['my_order']

        

    

class Footer_Page(models.Model):
    MENU_CHOICES = (
        ('Menu1', 'Menu principale'),
        ('Menu2', 'Menu legal'),
    )

    title = models.CharField(max_length=200)
    menu = models.CharField(max_length=5, choices=MENU_CHOICES)
    slug = models.SlugField("url", unique=True, default="", null=False)
    content = models.TextField(null=True, blank=True)
    my_order = models.PositiveIntegerField("ordina", default=0, blank=False, null=False)
  
    def __str__(self):
        return self.title
    
    def get_pages(self):
        return self.pages()
    

    class Meta:
        verbose_name = "Pi pagina"
        verbose_name_plural = "Piè pagine"
        ordering = ['my_order']




   
    
