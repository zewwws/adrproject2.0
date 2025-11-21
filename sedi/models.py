from django.db import models
from django.utils.text import slugify

class Sede(models.Model):
    name = models.CharField(max_length=50)
    short_name = models.CharField(max_length=5)
    address = models.TextField(null=True, blank=True)
    slug = models.SlugField("url", default="", max_length=255, unique=True, blank=True)
    tel = models.CharField(max_length=20)
    image = models.ImageField(upload_to='sedi_images/', null=True, blank=True)
    my_order = models.PositiveIntegerField("ordina", default=0, blank=False, null=False)
  
    def __str__(self):
        return self.name


    def save(self, *args, **kwargs):
        # Auto-generate slug from the title if not provided
        if not self.slug:
            self.slug = slugify(self.name)
        super(Sede, self).save(*args, **kwargs)

    class Meta:
        verbose_name = "Sede"
        verbose_name_plural = "Sedi"
        ordering = ['my_order']
