from django.conf import settings
from django.conf.urls.static import static

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path('', include("servizi.urls")),  
    path('modulistica/', include("modulistica.urls")),  
] 

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


urlpatterns.extend(
    [path('ckeditor/', include('ckeditor_uploader.urls')),]

    
)



