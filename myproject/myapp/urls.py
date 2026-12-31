from django.urls import path
from .import views
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('',views.bookform,name='bookform'),
    path('insert',views.insertbook,name='insert'),
    path('showbook',views.showbook,name='showbook'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)