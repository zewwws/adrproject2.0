from django.db.models.base import Model as Model
from django.shortcuts import render
from django.views.generic import DetailView
from servizi.models import Servizio, Footer_Page

def home(request):
    return render(request, "home.html")

def servizi(request):
    servizi = Servizio.objects.all()   # <-- this fills the carousel
    return render(request, "servizi.html", {"servizi": servizi})

class ServizioDetail(DetailView):
    model = Servizio
    template_name = 'servizi/servizio_detail.html'
    context_object_name = 'servizio'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['pages'] = self.object.pages.all()  # or use self.object.get_pages()
        return context
       
class Footer_Page_Detail(DetailView):
    model = Footer_Page
    template_name = 'servizi/footer_page_detail.html'
    context_object_name = 'footer_page'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        print(context)  # Check the console to see the context
        return context

