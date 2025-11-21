from .models import Footer_Page

def footer_pages(request):
    menu_principale_pages = Footer_Page.objects.filter(menu='Menu1')
    menu_legal_pages = Footer_Page.objects.filter(menu='Menu2')

    return {
        'menu_principale_pages': menu_principale_pages,
        'menu_legal_pages': menu_legal_pages,
    }



