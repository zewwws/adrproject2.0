from django.urls import path

from servizi.views import *


urlpatterns = [
     path("", home, name='home'),
     path('professionisti/', ProfessionistiListView.as_view(), name='professionisti_list_page'),
     path("servizi/", home, name='home'),
     path('servizi/<slug:slug>/', ServizioDetail.as_view(), name='servizio-detail'),
     path('sedi/<slug:slug>/', Sede_Detail.as_view(), name='sede_page'),
     path('<slug:slug>/', Footer_Page_Detail.as_view(), name='footerpage-detail'),
     path('professionisti/<str:presso_adr>/', filtered_professionisti_by_presso_adr.as_view(), name='filtered_professionisti_by_presso_adr'),
     path('professionisti/<slug:slug>/', Professionista_Detail.as_view(), name='professionista_detail_page'),
        
]





