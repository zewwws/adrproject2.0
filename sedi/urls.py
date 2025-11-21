from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.sedi_list, name="sede_list"),
    path("<int:pk>/", views.sede_detail, name="sede_detail"),
]