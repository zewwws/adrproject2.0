from django import template

from servizi.models import Servizio


register = template.Library()


@register.inclusion_tag('includes/header.html')
def header():
    servizi = Servizio.objects.all()
    return {'servizi': servizi}



@register.inclusion_tag('includes/carousel.html')
def carousel():
    servizi = Servizio.objects.all()
    return {'servizi': servizi}




