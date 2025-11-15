from .models import Footer_Page, Sede, Professionista

def footer_pages(request):
    # Fetch pages for Menu 1 and Menu 2
    menu_principale_pages = Footer_Page.objects.filter(menu='Menu1')
    menu_legal_pages = Footer_Page.objects.filter(menu='Menu2')

    return {
        'menu_principale_pages': menu_principale_pages,
        'menu_legal_pages': menu_legal_pages,
    }



def sede(request):
    # Fetch pages for Menu 1 and Menu 2
    sedi= Sede.objects.all()
  
    return {
        'sedi': sedi,
    }


def professionista(request):
    professionisti= Professionista.objects.all()
  
    return {
        'professionisti': professionisti,
    }
