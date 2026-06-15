from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from . import views

app_name = 'firstapp'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('savedata/', views.crud.savedata, name='savedata'),
    path('updatedata/', views.crud.updatedata, name='updatedata'),
    path('<int:pk>/editdata/', views.crud.editdata, name='editdata'),
    path('<int:pk>/deletedata/', views.crud.deletedata, name='deletedata'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)