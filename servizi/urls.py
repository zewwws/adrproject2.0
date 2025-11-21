from django.urls import path
from servizi.views import *

urlpatterns = [
    path("", home, name="home"),
    path("servizi/", servizi, name='servizi'),
    path('servizi_d/<slug:slug>/', ServizioDetail.as_view(), name='servizio-detail'),
    path('footer/<slug:slug>/', Footer_Page_Detail.as_view(), name='footerpage-detail'),
]
