from django.db import models
from django.utils.text import slugify

# Create your models here.


class Servizio(models.Model):
    title = models.CharField(max_length=200)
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






class Sede(models.Model):
    title = models.CharField(max_length=50)
    short_title = models.CharField(max_length=5)
    address = models.TextField(null=True, blank=True)
    slug = models.SlugField("url", default="", max_length=255, unique=True, blank=True)
    tel = models.CharField(max_length=20)
    image = models.ImageField(upload_to='sede_images/', null=True, blank=True)
    my_order = models.PositiveIntegerField("ordina", default=0, blank=False, null=False)
  
    def __str__(self):
        return self.title 


    def save(self, *args, **kwargs):
        # Auto-generate slug from the title if not provided
        if not self.slug:
            self.slug = slugify(self.title)
        super(Sede, self).save(*args, **kwargs)

    class Meta:
        verbose_name = "Sede"
        verbose_name_plural = "Sedi"
        ordering = ['my_order']






class Modulistica(models.Model):
    file_title = models.CharField(max_length=255)
    file_type = models.CharField(max_length=50)
    file_descrizione = models.CharField(max_length=255)
    documento = models.FileField(upload_to='uploads/') 
    slug = models.SlugField("url", default="", null=False)

    def __str__(self):
        return self.file_title
    
    class Meta:
        verbose_name = "Modulistica"
        verbose_name_plural = "Modulistica"
     




class Materia(models.Model):
    nome = models.CharField("Nome", max_length=200)

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Materia"
        verbose_name_plural = "Materie"




class Professionista(models.Model):
    MENU_CHOICES = (
        
        ('Mediatore', 'Mediatore'),
        ('Arbitro', 'Arbitro'),
        ('EspertoDomini', 'Esperto Domini'),
        ('Consulente', 'Consulente Tecnico'),
     ) 
      
    first_name = models.CharField("Nome", max_length=200)
    last_name = models.CharField("Cognome", max_length=200)
    slug = models.SlugField("url", unique=True, default="", null=False)
    bio = models.TextField("Descrizione", null=True, blank=True)
    presso_adr = models.CharField(max_length=50, null=True, choices=MENU_CHOICES)
    sede = models.ForeignKey(Sede, null=True, blank=True, on_delete=models.SET_NULL, related_name='professionisti')
    materia = models.ManyToManyField(Materia, related_name='specializzazioni')
    my_order = models.PositiveIntegerField("ordina", default=0, blank=False, null=False)
    image = models.ImageField(upload_to='sede_images/', null=True, blank=True)

    def __str__(self):
        return f"{self.last_name} {self.first_name} professionista presso {self.sede.short_title}"
    
    def save(self, *args, **kwargs):
        # Auto-generate slug from the title if not provided
        if not self.slug:
            self.slug = slugify(self.last_name)
        super(Professionista, self).save(*args, **kwargs)  

    class Meta:
        verbose_name = "Professionista"
        verbose_name_plural = "Professinisti"
        ordering = ['my_order']

    

   
    
