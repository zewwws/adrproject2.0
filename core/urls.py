from django.conf import settings
from django.conf.urls.static import static

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("sedi/", include('sedi.urls')),
    path("", include("servizi.urls")),  
   

] 

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns.extend( [path('ckeditor5/', include('django_ckeditor_5.urls')),] )
