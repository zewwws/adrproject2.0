
from typing import Any
from django.db.models.base import Model as Model
from django.db.models.query import QuerySet
from django.shortcuts import render, get_object_or_404
from django.views import View
from django import template
from django.views.generic import ListView, DetailView
from django.urls import reverse
from django.http import HttpResponseRedirect
from django.db.models import Q 


from servizi.models import Servizio, Pagina, Footer_Page, Sede, Professionista, Materia
from .forms import ProfessionistiFilterForm

def home(request):
    return render(request, 'home.html', )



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




class Sede_Detail(DetailView):
    model = Sede
    template_name = 'servizi/sede_detail.html'
    context_object_name = 'sede'












    



# / PROFESSIONISTI
    

class ProfessionistiListView(ListView):
    model = Professionista
    template_name = 'servizi/professionisti_list.html'
    context_object_name = 'professionisti_list'
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter_form'] = ProfessionistiFilterForm(
            self.request.GET,
            sede_choices=Sede.objects.all(),
            materia_choices=Materia.objects.all(),
        )
        return context
    

    def get_queryset(self):
        queryset = super().get_queryset()

        # Fetch all Sede and Materia objects to populate the choices in the form
        sede_choices = Sede.objects.all()
        materia_choices = Materia.objects.all()

        # Initialize the form with choices
        filter_form = ProfessionistiFilterForm(
            self.request.GET,
            sede_choices=sede_choices,
            materia_choices=materia_choices,
        )

        # Check form validity
        if filter_form.is_valid():
            # Apply filters if provided in the form
            sede = filter_form.cleaned_data.get('sede')
            if sede:
                queryset = queryset.filter(sede_id=sede)

            materia = filter_form.cleaned_data.get('materia')
            if materia:
                queryset = queryset.filter(materia=materia)

            presso_adr = filter_form.cleaned_data.get('presso_adr')
            if presso_adr:
                queryset = queryset.filter(presso_adr=presso_adr)

            search_query = filter_form.cleaned_data.get('search')
            if search_query:
                queryset = queryset.filter(
                    Q(first_name__icontains=search_query) | Q(last_name__icontains=search_query)
                )

        return queryset

  






class filtered_professionisti_by_presso_adr(ListView):
    model = Professionista
    template_name = 'servizi/professionisti_list.html'
    context_object_name = 'professionisti_list'
    paginate_by = 10


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter_form'] = ProfessionistiFilterForm(
            self.request.GET,
            sede_choices=Sede.objects.all(),
            materia_choices=Materia.objects.all(),
        )
        return context  
   

    def get_queryset(self):
        queryset = super().get_queryset()

        # Fetch all Sede and Materia objects to populate the choices in the form
        sede_choices = Sede.objects.all()
        materia_choices = Materia.objects.all()

        # Initialize the form with choices
        filter_form = ProfessionistiFilterForm(
            self.request.GET,
            sede_choices=sede_choices,
            materia_choices=materia_choices,
        )

        # Check form validity
        if filter_form.is_valid():
            # Apply filters if provided in the form
            sede = filter_form.cleaned_data.get('sede')
            if sede:
                queryset = queryset.filter(sede_id=sede)

            materia = filter_form.cleaned_data.get('materia')
            if materia:
                queryset = queryset.filter(materia=materia)

            presso_adr = filter_form.cleaned_data.get('presso_adr')
            if presso_adr:
                queryset = queryset.filter(presso_adr=presso_adr)

            search_query = filter_form.cleaned_data.get('search')
            if search_query:
                queryset = queryset.filter(
                    Q(first_name__icontains=search_query) | Q(last_name__icontains=search_query)
                )

            # Add any additional filtering logic based on your requirements

        return queryset


    def get_queryset(self):
         presso_adr = self.kwargs['presso_adr']
         print(f"Provided presso_adr: {presso_adr}")
         queryset = Professionista.objects.filter(presso_adr=presso_adr)
         print(f"Filtered queryset for {presso_adr}: {queryset}")
         return queryset







class Professionista_Detail(DetailView):
    model = Professionista
    template_name = 'servizi/professionista_detail.html'
    context_object_name = 'professionisti_list'






